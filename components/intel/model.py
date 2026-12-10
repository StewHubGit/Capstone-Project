"""Intel Project 1: dependency-free, linked consolidated FCFF valuation engine.

All financial amounts and shares are billions. No network requests at runtime.
Run `python Project1_Intel/model.py --help` from the parent directory.
"""
import argparse
import copy
import csv
from datetime import date
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOL = 1e-8


def load():
    return json.loads((ROOT / 'inputs.json').read_text(encoding='utf-8'))


def close(label, actual, expected):
    if abs(actual - expected) > TOL:
        raise ValueError(f'{label}: {actual:.9f} != {expected:.9f}; gap {actual-expected:.9f}')


def historical_checks(d):
    h, q = d['history_2025'], d['june_2026']
    close('2025 gross profit', h['revenue']-h['cost_of_sales'], h['gross_profit'])
    close('2025 EBIT to filing', h['gross_profit']-h['rd']-h['sga']-h['restructuring'], h['ebit'])
    close('2025 pretax', h['ebit']+h['investment_gains']+h['interest_and_other'], h['pretax'])
    close('2025 NI', h['pretax']-h['tax'], h['net_income'])
    close('2025 parent NI', h['net_income']-h['nci_income'], h['parent_income'])
    close('2025 cash flow to restricted cash', h['cash_start']+h['cfo']+h['cfi']+h['cff'], h['cash_restricted_end'])
    close('2025 restricted cash exclusion', h['cash_restricted_end']-h['restricted_cash'], h['cash'])
    for name, b in [('2025', h), ('June 2026', q)]:
        assets = sum(b[k] for k in ['cash','short_investments','ar','inventory','other_ca','ppe','equity_investments','goodwill','intangibles','other_lta'])
        liabilities = sum(b[k] for k in ['ap','accrued_comp','short_debt','other_cl','long_debt','other_ltl','nci','equity']) + b.get('tax_payable',0)
        close(name+' assets to filing', assets, b['assets'])
        close(name+' BS to filing', liabilities, b['assets'])
    close('H1 2026 cash flow', q['h1_cash_restricted_start']+q['h1_cfo']+q['h1_cfi']+q['h1_cff'], q['h1_cash_restricted_end'])
    close('H1 restricted cash to BS', q['cash']+q['restricted_current']+q['restricted_long'],q['h1_cash_restricted_end'])
    close('H1 external segment revenue', sum(q[k] for k in ['h1_ccpg','h1_dcai','h1_external_foundry','h1_other','h1_revenue_residual']),q['h1_revenue'])
    return {'status':'PASS', 'tolerance_billions':TOL, '2025_base_reconciles':True, 'june_2026_reconciles':True, 'restricted_cash_reconciles':True}


def shares(d, conditional=False):
    q = d['june_2026']
    total = q['shares_outstanding'] + d['offering']['shares'] + q['escrow_shares'] + q['employee_dilution']
    return total + (d['assumptions']['conditional_warrant_shares'] if conditional else 0)


def bs_totals(b):
    assets = sum(b[k] for k in ['cash','operating_ca','ppe','equity_investments','other_lta'])
    claims = sum(b[k] for k in ['operating_cl','debt','other_ltl','nci','equity'])
    return assets, claims


def opening(d):
    q, o = d['june_2026'], d['offering']
    # Reclassify the share-settled escrow derivative to equity and include all
    # unreleased escrow shares in the prospective denominator. Never count both.
    b = {
        'cash':q['cash']+q['short_investments']+o['net_cash'],
        'operating_ca':q['ar']+q['inventory']+q['other_ca']-q['restricted_current'],
        'ppe':q['ppe'], 'equity_investments':q['equity_investments'],
        'other_lta':q['goodwill']+q['intangibles']+q['other_lta']+q['restricted_current'],
        'operating_cl':q['ap']+q['accrued_comp']+q['other_cl']-q['escrow_current'],
        'debt':q['short_debt']+q['long_debt'],
        'other_ltl':q['other_ltl']-(q['escrow_total']-q['escrow_current']),
        'nci':q['nci'], 'equity':q['equity']+o['net_cash']+q['escrow_total']}
    close('post-offering / escrow pro forma BS', *bs_totals(b))
    return b


def check_row(r, prior):
    a,l=bs_totals(r)
    close(str(r['year'])+' balance sheet',a,l)
    close(str(r['year'])+' cash flow to BS cash',prior['cash']+r['cfo']+r['cfi']+r['cff'],r['cash'])
    close(str(r['year'])+' PP&E',prior['ppe']+r['capex']-r['da']+r['amortization'],r['ppe'])
    close(str(r['year'])+' intangible amortization',prior['other_lta']-r['amortization'],r['other_lta'])
    close(str(r['year'])+' retained parent equity',prior['equity']+r['parent_net_income'],r['equity'])
    close(str(r['year'])+' minority equity',prior['nci']+r['nci_income'],r['nci'])
    close(str(r['year'])+' working capital',r['operating_ca']-r['operating_cl']-(prior['operating_ca']-prior['operating_cl']),r['delta_nwc'])
    close(str(r['year'])+' FCFF cash reconciliation',r['cfo']+r['interest']-r['cash_tax_shield']-r['capex'],r['fcff'])
    if r['cash'] < 0 or r['debt'] < 0 or r['ppe'] < 0 or r['operating_cl'] < 0:
        raise ValueError(f"{r['year']}: negative cash, debt, PP&E or operating liabilities")
    return {'balance_gap':a-l,'cash_flow_gap':prior['cash']+r['cfo']+r['cfi']+r['cff']-r['cash'], 'status':'PASS'}


def period(d,b,year,revenue,ebit,gross_margin,da,capex,end_nwc,repayment,interest_fraction=1):
    a=d['assumptions']
    interest=b['debt']*a['cost_debt']*interest_fraction
    pretax=ebit-interest
    tax=max(0,pretax)*a['tax']  # No speculative cash refunds or NOL monetization.
    operating_tax=max(0,ebit)*a['tax']
    shield=operating_tax-tax
    net_income=pretax-tax
    nci_income=net_income*a['nci_income_share']
    dnwc=end_nwc-(b['operating_ca']-b['operating_cl'])
    cfo=net_income+da-dnwc
    repayment=min(repayment,b['debt'])
    cash_pre=b['cash']+cfo-capex-repayment
    # A financing requirement stays visible instead of breaking the downside.
    draw=max(0,a['minimum_operating_cash']-cash_pre)
    amort=a['h2_intangible_amortization'] if year=='H2 2026E' else a['annual_intangible_amortization']
    r={**b,'year':year,'revenue':revenue,'gross_profit':revenue*gross_margin,
       'cost_of_sales':revenue*(1-gross_margin),'ebit':ebit,
       'operating_expenses':revenue*gross_margin-ebit,'interest':interest,
       'pretax':pretax,'tax':tax,'net_income':net_income,'nci_income':nci_income,
       'parent_net_income':net_income-nci_income,'da':da,'capex':capex,
       'delta_nwc':dnwc,'cfo':cfo,'cfi':-capex,'debt_repayment':repayment,
       'new_debt':draw,'cff':draw-repayment,'cash':cash_pre+draw,
       'cash_tax_shield':shield,'nopat':ebit-operating_tax,
       'fcff':ebit-operating_tax+da-capex-dnwc,
       'amortization':amort,'ppe':b['ppe']+capex-da+amort,
       'other_lta':b['other_lta']-amort,'debt':b['debt']-repayment+draw,
       'nci':b['nci']+nci_income,'equity':b['equity']+net_income-nci_income}
    # Keep the H2 closing operating asset base on the FY revenue basis.
    annual_revenue=a['base_2026_revenue'] if year=='H2 2026E' else revenue
    r['operating_ca']=annual_revenue*a['operating_ca_ratio']
    r['operating_cl']=r['operating_ca']-end_nwc
    r['total_assets'],r['total_liabilities_equity']=bs_totals(r)
    r['checks']=check_row(r,b)
    return r


def bridge_2026(d):
    a,q=d['assumptions'],d['june_2026']
    b=opening(d)
    revenue=a['base_2026_revenue']-q['h1_revenue']
    r=period(d,b,'H2 2026E',revenue,revenue*a['h2_ebit_margin'],a['h2_gross_margin'],
             revenue*a['h2_da_ratio'],revenue*a['h2_capex_ratio'],
             a['base_2026_revenue']*a['nwc_ratio'],a['annual_debt_repayment']/2,0.5)
    start,end=date(2026,6,27),date(2026,12,26)
    valuation=date.fromisoformat(d['metadata']['valuation_date'])
    if not start < valuation < end:
        raise ValueError('Valuation date must fall inside the modeled H2 2026 bridge')
    elapsed=(valuation-start).days/(end-start).days
    current={k:b[k]+(r[k]-b[k])*elapsed for k in b}
    close('estimated valuation-date BS',*bs_totals(current))
    return {'h2':r,'june_pro_forma':b,'valuation_bs_estimate':current,
            'elapsed_h2_fraction':elapsed,'remaining_h2_fraction':1-elapsed,
            'stub_years':(end-valuation).days/365,
            'normalized_2026_ebit':q['h1_ebit']+q['h1_restructuring']+r['ebit'],
            'reported_basis_2026e_ebit':q['h1_ebit']+r['ebit']}


def forecast(d, case='base', extra_foundry_loss=0, capex_shift=0, margin_shift=0):
    a,c=d['assumptions'],d['cases'][case]
    bridge=bridge_2026(d)
    b=bridge['h2']
    segments={k:a['base_2026_'+k] for k in ['ccpg','dcai','external_foundry','other']}
    close('2026 operating revenue components',sum(segments.values()),a['base_2026_revenue'])
    rows=[]
    for i,y in enumerate(d['metadata']['forecast_years']):
        for k in segments:
            g=c[('external' if k=='external_foundry' else k)+'_growth'][i]
            segments[k]*=1+g
        revenue=sum(segments.values())
        ccpg_ebit=segments['ccpg']*c['ccpg_margin'][i]
        dcai_ebit=segments['dcai']*c['dcai_margin'][i]
        foundry_ebit=c['foundry_ebit'][i]-extra_foundry_loss
        net_corp=c['net_corporate_cost'][i]
        ebit=ccpg_ebit+dcai_ebit+foundry_ebit-net_corp+margin_shift*revenue
        r=period(d,b,y,revenue,ebit,c['gross_margin'][i],revenue*c['da_ratio'][i],
                 revenue*(c['capex_ratio'][i]+capex_shift),revenue*a['nwc_ratio'],a['annual_debt_repayment'])
        r.update({k+'_revenue':v for k,v in segments.items()})
        r.update(ccpg_ebit=ccpg_ebit,dcai_ebit=dcai_ebit,foundry_ebit=foundry_ebit,net_corporate_cost=net_corp,ebit_margin=ebit/revenue)
        rows.append(r)
        b=r
    return bridge,rows


def wacc(d):
    a=d['assumptions']
    close('WACC weights',a['equity_weight']+a['debt_weight'],1)
    ke=a['risk_free']+a['beta']*a['erp']
    return ke*a['equity_weight']+a['cost_debt']*(1-a['tax'])*a['debt_weight']


def value(d, bridge, rows, discount=None, growth=None, conditional=False):
    a=d['assumptions']
    w=wacc(d) if discount is None else discount
    g=a['terminal_growth'] if growth is None else growth
    if not (0 <= g < w) or not 0 < a['terminal_roic'] or g >= a['terminal_roic']:
        raise ValueError('Require 0 <= growth < WACC and growth < positive terminal ROIC')
    t=bridge['stub_years']
    stub_fcff=bridge['h2']['fcff']*bridge['remaining_h2_fraction']
    pv_stub=stub_fcff/(1+w)**t
    pv_explicit=sum(r['fcff']/(1+w)**(t+i+1) for i,r in enumerate(rows))
    terminal_nopat=rows[-1]['nopat']*(1+g)
    if terminal_nopat <= 0:
        raise ValueError('Nonpositive terminal NOPAT: select a recovery path or explicit liquidation method')
    # Sustainable growth requires reinvestment. D&A is not free terminal growth.
    terminal_reinvestment=terminal_nopat*g/a['terminal_roic']
    terminal_fcff=terminal_nopat-terminal_reinvestment
    tv=terminal_fcff/(w-g)
    pv_tv=tv/(1+w)**(t+len(rows))
    ev=pv_stub+pv_explicit+pv_tv
    b=bridge['valuation_bs_estimate']
    excess_cash=max(0,b['cash']-a['minimum_operating_cash'])
    investments=b['equity_investments']*(1-a['investment_haircut'])
    minority=b['nci']*a['nci_value_multiplier']
    warrant_cash=a['conditional_warrant_shares']*a['conditional_warrant_strike'] if conditional else 0
    lease_claim=a['finance_lease_claim_proxy']
    equity=ev+excess_cash+investments-b['debt']-minority-lease_claim+warrant_cash
    denominator=shares(d,conditional)
    terminal_sales=rows[-1]['revenue']*(1+g)
    terminal_wc=terminal_sales*a['nwc_ratio']*g/(1+g)
    terminal_da=terminal_sales*d['cases']['base']['da_ratio'][-1]
    return {'wacc':w,'terminal_growth':g,'pv_stub':pv_stub,'pv_explicit':pv_explicit,
            'terminal_nopat':terminal_nopat,'terminal_reinvestment':terminal_reinvestment,
            'terminal_fcff':terminal_fcff,'terminal_value':tv,'pv_terminal':pv_tv,
            'terminal_share_of_ev':pv_tv/ev,'enterprise_value':ev,
            'excess_cash':excess_cash,'investments_after_haircut':investments,
            'debt':b['debt'],'nci_value_proxy':minority,'finance_lease_claim_proxy':lease_claim,'warrant_exercise_cash':warrant_cash,
            'equity_value':equity,'diluted_shares':denominator,'per_share':max(0,equity)/denominator,
            'terminal_da':terminal_da,'terminal_delta_nwc':terminal_wc,
            'terminal_capex':terminal_da+terminal_reinvestment-terminal_wc,
            'total_new_debt':sum(r['new_debt'] for r in rows)}


def comparables(d):
    p=d['amd']
    amd_revenue=p['fy2025_revenue']+p['h12026_revenue']-p['h12025_revenue']
    eps=p['fy2025_continuing_eps']+p['h12026_continuing_eps']-p['h12025_continuing_eps']
    cap=p['price']*p['diluted_claim_shares']
    ev=cap+p['debt']-p['cash']
    q,h=d['june_2026'],d['history_2025']
    target_revenue=h['revenue']+q['h1_revenue']-q['h1_2025_revenue']
    b=bridge_2026(d)['valuation_bs_estimate']
    target_cap=d['metadata']['market_close']*shares(d)
    # Same EV definition on both sides: diluted claim equity + debt + NCI -
    # unrestricted cash/short investments. No strategic investment deduction.
    target_ev=target_cap+b['debt']+d['assumptions']['finance_lease_claim_proxy']+b['nci']-b['cash']
    multiple=ev/amd_revenue
    implied_ev=multiple*target_revenue
    implied_equity=implied_ev+max(0,b['cash']-d['assumptions']['minimum_operating_cash'])+b['equity_investments']*(1-d['assumptions']['investment_haircut'])-b['debt']-b['nci']-d['assumptions']['finance_lease_claim_proxy']
    return {'amd_ltm_revenue':amd_revenue,'amd_ltm_continuing_eps':eps,
            'amd_diluted_claim_equity':cap,'amd_enterprise_value':ev,'amd_ev_sales':multiple,
            'amd_pe_continuing':p['price']/eps,'intel_ltm_revenue':target_revenue,
            'intel_diluted_claim_ev':target_ev,'intel_ev_sales':target_ev/target_revenue,
            'intel_reported_pe':None,'amd_multiple_implied_intel_per_share':implied_equity/shares(d),
            'intel_pe_reason':'Negative reported Intel earnings; no meaningful positive P/E valuation'}


def reverse(d,bridge,rows):
    target=d['metadata']['market_close']
    def shifted(shift):
        out=copy.deepcopy(rows)
        for r in out:
            r['ebit']+=shift*r['revenue']
            old_nopat=r['nopat']
            r['nopat']=r['ebit']-max(0,r['ebit'])*d['assumptions']['tax']
            r['fcff']+=r['nopat']-old_nopat
        return out
    lo,hi=0,1
    if value(d,bridge,shifted(hi))['per_share'] < target:
        raise ValueError('Reverse DCF target exceeds even 100 percentage points of additional EBIT margin')
    for _ in range(100):
        mid=(lo+hi)/2
        if value(d,bridge,shifted(mid))['per_share'] < target:
            lo=mid
        else:
            hi=mid
    result=shifted((lo+hi)/2)
    return {'margin_shift':(lo+hi)/2,'terminal_ebit_margin':result[-1]['ebit']/result[-1]['revenue'],
            'terminal_ebit':result[-1]['ebit'],'reproduced_price':value(d,bridge,result)['per_share'],
            'basis':'Uniform percentage-point EBIT margin uplift in all five forecast years; base revenue, capex, D&A, working capital, WACC, growth, ROIC and bridge fixed; diagnostic, not a fresh forecast'}


def run(d):
    checks=historical_checks(d)
    cases={}
    for name in d['cases']:
        b,r=forecast(d,name)
        cases[name]={'cause':d['cases'][name]['cause'],'bridge':b,'statements':r,'valuation':value(d,b,r)}
    b,r=forecast(d)
    sensitivity=[{'wacc':w,'growth':g,'per_share':value(d,b,r,w,g)['per_share']}
                 for w in [0.08,0.09,wacc(d),0.11,0.12] for g in [0.02,0.025,0.03,0.035,0.04]]
    stress={}
    for name,case,loss,cap in [('Foundry_delay_and_capacity_spend','low',2,0.08),
                                ('Capex_overrun','base',0,0.05)]:
        sb,sr=forecast(d,case,loss,cap)
        sv=value(d,sb,sr)
        stress[name]={'statements':sr,'valuation':sv,
            'conditional_action':'DO NOT INITIATE; remove from active watch until funding and execution recover' if case=='low' else 'WATCH / DEFER; require capex-backed cash conversion'}
    stress['Loss_of_foundry_control_warrants']={'valuation':value(d,b,r,conditional=True),
        'conditional_action':'WATCH / DEFER; denominator-only warrant test, not a divestiture valuation. A transaction needs a new operating/NCI bridge.'}
    low_returns=copy.deepcopy(d)
    low_returns['assumptions']['terminal_roic']=0.06
    stress['Persistent_low_terminal_returns']={'valuation':value(low_returns,b,r),
        'conditional_action':'WATCH / DEFER; terminal ROIC of 6% doubles required reinvestment; require evidence of adequate incremental returns before initiation.'}
    return {'metadata':d['metadata'],'historical_checks':checks,'cases':cases,
            'sensitivity':sensitivity,'stress':stress,'comparables':comparables(d),'reverse_dcf':reverse(d,b,r),
            'partner_challenge_status':'MISSING: Weeks 5-6 challenge exercise required' if not d['partner_challenges'] else 'Complete: AI-generated Weeks 5-6 exercise, assigned partner Pete Meixner; see ASSUMPTIONS.md and inputs.json',
            'partner_challenges':d['partner_challenges'],
            'inputs_sha256':hashlib.sha256((ROOT/'inputs.json').read_bytes()).hexdigest(),
            'engine_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def table(headers,records):
    return '\n'.join(['| '+' | '.join(str(x) for x in headers)+' |',
                      '| '+' | '.join('---' for _ in headers)+' |']+
                     ['| '+' | '.join(str(x) for x in row)+' |' for row in records])


def report(d,result):
    cases=result['cases']; base=cases['base']; v=base['valuation']; b=base['bridge']
    low,high=cases['low']['valuation']['per_share'],cases['high']['valuation']['per_share']
    c=result['comparables']; rev=result['reverse_dcf']
    lines=['# Intel Project 1 — visible model results',
      f"Prepared {d['metadata']['prepared_date']}; valuation at the {d['metadata']['valuation_date']} close. USD billions except per-share prices. All forecast values are analyst judgments and model outputs.",
      f"**Conditional committee action: WATCH / DEFER.** Causal DCF range **${low:.0f}–${high:.0f} per estimated diluted share**, base reference ${v['per_share']:.2f}, versus **${d['metadata']['market_close']:.2f}** observed close ([price source]({d['sources']['PRICE']['url']})). No scenario probabilities are assigned. Screening has no weight in the valuation.",
      '## Cases',table(['Case','2031 revenue','2031 EBIT margin','EV','Equity','Value/share','TV / EV','New debt'],
        [[k,f"{x['statements'][-1]['revenue']:.3f}",f"{x['statements'][-1]['ebit_margin']:.1%}",f"{x['valuation']['enterprise_value']:.3f}",f"{x['valuation']['equity_value']:.3f}",f"${x['valuation']['per_share']:.2f}",f"{x['valuation']['terminal_share_of_ev']:.1%}",f"{x['valuation']['total_new_debt']:.3f}"] for k,x in cases.items()])]
    lines += [f"**{k}:** {x['cause']}." for k,x in cases.items()]
    lines += ['## Five-year base statements',
      'Consolidated forecast, 2027–2031. Other operating expenses are gross profit less the separately modeled segment EBIT reconciliation; D&A is already inside operating earnings and added back once in cash flow. No future SBC addback: employee compensation is treated as a cash-equivalent economic cost. Financing never enters FCFF.']
    groups={
      'Income statement and segment drivers':['ccpg_revenue','dcai_revenue','external_foundry_revenue','other_revenue','revenue','cost_of_sales','gross_profit','operating_expenses','ccpg_ebit','dcai_ebit','foundry_ebit','net_corporate_cost','ebit','interest','pretax','tax','net_income','nci_income','parent_net_income'],
      'Balance sheet':['cash','operating_ca','ppe','equity_investments','other_lta','total_assets','operating_cl','debt','other_ltl','nci','equity','total_liabilities_equity'],
      'Cash flow and FCFF':['net_income','da','amortization','delta_nwc','cfo','capex','cfi','debt_repayment','new_debt','cff','cash','nopat','fcff']}
    for label,keys in groups.items():
        lines += ['### '+label,table(['Line']+[str(r['year']) for r in base['statements']],[[k]+[f'{r[k]:.3f}' for r in base['statements']] for k in keys])]
    lines += ['## Base-year normalization and 2026 bridge',
      f"FY2025 reported EBIT -2.214 + separately identified restructuring 2.191 = normalized EBIT **-0.023**. Product ramp reserves, SBC, R&D and amortization remain costs. Historical reported revenue 52.853 is not used as a same-perimeter growth base: Altera was deconsolidated during 2025. The operational base is post-deconsolidation H1 2026 plus explicit H2 2026 estimates. H1 reported EBIT -1.340 + restructuring 4.240 = normalized H1 EBIT 2.900. H2 revenue {b['h2']['revenue']:.3f} at 13.5% EBIT margin yields H2 EBIT {b['h2']['ebit']:.3f}; full-year 2026E reported-basis EBIT {b['reported_basis_2026e_ebit']:.3f} + H1 normalization 4.240 = normalized 2026E EBIT **{b['normalized_2026_ebit']:.3f}** on revenue 62.500. These are earnings adjustments, not extra cash inflows. See [normalization catalog](NORMALIZATION.md).",
      'June cash and liquid investments 29.727 + full-option net offering proceeds 22.620 = 52.347. Current restricted cash 0.170 moves to fixed other assets. Escrow current derivative 8.800 and noncurrent derivative 6.770 move to equity; all 0.143bn escrow shares enter diluted claims instead. Other liabilities are held at their reclassified balances. Estimated net offering cash is not guaranteed transaction settlement cash.',
      'D&A includes separate identified-intangible amortization of 0.469 in H2 2026 and 0.400 each forecast year. Amortization reduces the intangibles included in other long-term assets; the rest of D&A reduces PP&E. No acquisitions, buybacks, dividends, disposal gains, nonoperating investment income, new grants or partner contributions are forecast. Consolidated net income is allocated 10% to NCI and 90% to parent equity as a modeling judgment, with both equity accounts rolling forward and no minority distributions. Consolidated FCFF therefore includes minority cash flows, and the estimated valuation-date minority claim is deducted in the bridge.',
      table(['H2 2026E line','Value'],[[k,f"{b['h2'][k]:.3f}"] for k in ['revenue','ebit','interest','tax','net_income','da','delta_nwc','cfo','capex','cfi','debt_repayment','new_debt','cff','cash','ppe','debt','equity','total_assets','total_liabilities_equity','fcff']]),
      f"All H2 changes are allocated linearly across June 27–December 26 (182 days). As of valuation, {b['elapsed_h2_fraction']:.1%} is elapsed; {b['remaining_h2_fraction']:.1%} remains. The offering is fully included before valuation. The estimated valuation BS cash is {b['valuation_bs_estimate']['cash']:.3f}, debt {b['valuation_bs_estimate']['debt']:.3f}. These are estimates, not an October filing. Only remaining H2 FCFF enters the DCF; elapsed estimated cash flows update the bridge. Each annual cash flow is discounted at stub-years + 1…5. The estimate must be replaced after Q3 results.",
      '## FCFF DCF and enterprise-to-equity bridge',
      f"Cost of equity = assumed 4.5% risk-free + 1.3 beta × 5.0% ERP = 11.0%. Assumed debt cost 6.0%, normalized tax 25%, target weights 85% equity / 15% debt give **WACC {v['wacc']:.3%}**. These are analyst capital-market assumptions as of October 19, not verified market observations. Terminal growth 3%; terminal ROIC 12%; year-end discounting.",
      'FCFF = EBIT − max(EBIT,0) × tax + D&A − gross capital spending − change in operating NWC. No interest, debt draws or debt repayments are deducted from FCFF. Historical capex includes vendor-financed PP&E payments; forecast capex includes all economic spending, with no new partner funding or government grants assumed.',
      table(['Component','USD bn'],[[k,f'{v[k]:.3f}'] for k in ['pv_stub','pv_explicit','pv_terminal','enterprise_value','excess_cash','investments_after_haircut','debt','nci_value_proxy','finance_lease_claim_proxy','warrant_exercise_cash','equity_value','diluted_shares']]),
      'Finance lease claim reserve is 0.133, an analyst proxy anchored to FY2025 undiscounted remaining finance-lease payments (10-K Note 19); it is not a disclosed October balance. June finance-lease payments of 0.832 are historical outflows, not a closing liability to capitalize. The reserve covers an existing nonoperating funding claim within the modeled fixed liabilities and is deducted separately from EV; no future lease principal is also deducted from FCFF. No new finance leases are assumed; all future asset additions require modeled capex cash. Reconcile the lease balance before initiation. AMD borrowing/finance obligations in reported debt are retained; no operating-lease debt is capitalized for either company. Other fixed operating liabilities remain in the operating perimeter and are not deducted a second time.',
      f"Equity = EV + excess liquid cash + investment value − debt − NCI. Operating cash reserve is 5.000; equity investments receive a 25% haircut. Estimated valuation-date NCI is deducted at 1× modeled book as a disclosed proxy for the minority claim on consolidated cash flows. No separate subsidiary value is added. Diluted shares = 5.043 June common + 0.242105262 offering + 0.143 escrow + 0.070 employee reserve = {v['diluted_shares']:.9f}bn. The 70m is an analyst reserve anchored to aggregate anti-dilutive exclusions, which do not isolate employee-only claims and may overlap contractual transactions. Removing that reserve alone raises base value to ${v['equity_value']/(v['diluted_shares']-0.070):.2f}. All escrow shares are assumed released without future government cash proceeds; future SBC stays an expense. Conditional foundry-control warrants are stressed separately.",
      f"Terminal NOPAT {v['terminal_nopat']:.3f}; required reinvestment = NOPAT × g / ROIC = {v['terminal_reinvestment']:.3f}; terminal FCFF **{v['terminal_fcff']:.3f}**. This supports terminal D&A {v['terminal_da']:.3f}, NWC investment {v['terminal_delta_nwc']:.3f} and capex {v['terminal_capex']:.3f}. TV is {v['terminal_share_of_ev']:.1%} of EV. Terminal reinvestment replaces year-5 spending mechanically falling to depreciation; sustained growth is not free.",
      '## WACC–growth sensitivity',
      table(['WACC / g','2.0%','2.5%','3.0%','3.5%','4.0%'],[[f'{w:.3%}']+[f"${x['per_share']:.2f}" for x in result['sensitivity'] if x['wacc']==w] for w in sorted(set(x['wacc'] for x in result['sensitivity']))]),
      '## Reverse DCF',
      f"Matching the observed ${rev['reproduced_price']:.2f} price requires a **{100*rev['margin_shift']:.1f} percentage-point uplift** to every annual base EBIT margin, ending at **{rev['terminal_ebit_margin']:.1%} EBIT margin** and {rev['terminal_ebit']:.3f} EBIT in 2031. {rev['basis']}. The implied EBIT margin exceeds the base terminal gross margin of 50%, so the fixed-revenue/fixed-gross-margin model has no economically feasible margin-only solution. Revenue, business mix, capital returns or discount-rate expectations would also have to change. This is not a unique explanation of the market price.",
      '## Multiples and disagreement',
      'Policy was specified in the September 10 peer note before the current calculations: listed advanced logic designers/manufacturers exposed to client, server or AI computing; qualify fabless and pure foundry models for capital/margin differences; exclude memory, software, assembly and IP licensing businesses. AMD is retained as a qualified product reference. TSMC remains a qualified foundry reference in the prior research, but its ADS/currency bridge is not reused without updated evidence. NVIDIA is not added just to raise the multiple. No control transaction is used because comparable control, synergy and date adjustments have not been established.',
      f"AMD LTM June 2026 sales = 34.639 + 21.789 − 15.123 = {c['amd_ltm_revenue']:.3f}; continuing diluted EPS = 2.61 + 2.22 − 0.91 = {c['amd_ltm_continuing_eps']:.2f}. Summed period EPS is an approximation because share denominators differ. Price ${d['amd']['price']:.2f} × 1.659bn Q2 weighted diluted shares used as a current claim-count estimate = diluted equity proxy {c['amd_diluted_claim_equity']:.3f}; plus debt 3.226 − cash/short investments 13.111 = EV {c['amd_enterprise_value']:.3f}. Latest AMD basic shares are 1.632bn; the higher denominator recognizes outstanding dilution and is an estimate, not conventional basic market capitalization. Both prices are October 19 closes; AMD financials are latest disclosed June balances, Intel uses its disclosed offering and explicit elapsed-period estimate. Both EV/sales measures use exactly the same definition: price × estimated diluted claims + debt + NCI − unrestricted cash/short investments. Strategic equity investments are not deducted in either comp EV; operating cash is not reserved in either comp EV. The DCF bridge separately reserves cash and values equity investments; that bridge is applied when translating the peer multiple into an Intel value. Operating leases remain in operating expenses and are excluded from EV debt for both companies. No provider EV or adjusted EBITDA label is used.",
      table(['Measure','AMD','Intel'],[['EV / LTM reported sales',f"{c['amd_ev_sales']:.2f}x",f"{c['intel_ev_sales']:.2f}x (diluted-claim EV estimate)"],['Price / LTM continuing reported diluted EPS',f"{c['amd_pe_continuing']:.2f}x",'NM: reported earnings negative']]),
      f"Applying AMD EV/sales mechanically to Intel's LTM sales {c['intel_ltm_revenue']:.3f} gives **${c['amd_multiple_implied_intel_per_share']:.2f}** per diluted share, a diagnostic rather than a recommended fair value. Intel's LTM includes pre-disposal Altera revenue; AMD has a different acquisition and foundry outsourcing mix. Sales do not account for Intel's Foundry losses, capital spending or returns on invested capital. AMD P/E capitalizes positive continuing earnings; Intel reported earnings are negative. DCF prices future cash conversion; the peer reference prices materially different growth and capital intensity. **The methods are not averaged.** DCF low/base/high is the committee range; the multiple gap identifies the economic claims to challenge.",
      '## Named what-if stresses',table(['Stress','Value/share','New debt','Conditional response'],[[k,f"${s['valuation']['per_share']:.2f}",f"{s['valuation']['total_new_debt']:.3f}",s['conditional_action']] for k,s in result['stress'].items()]),
      'Foundry delay uses the low case plus $2bn more annual Foundry losses and 8 percentage points more capital spending; it requires new borrowing. Capex overrun adds 5 percentage points of annual spending to base. These spending stresses retain steady-state 12% ROIC after 2031. Persistent_low_terminal_returns separately cuts terminal ROIC to 6%, holding the five annual forecasts, WACC and growth fixed: required terminal reinvestment doubles to 9.176 and terminal FCFF falls to 9.176. TV/EV can exceed 100% when explicit FCFF is negative. Conditional warrants add 0.241bn shares and $4.820bn cash at the $20 exercise price; full gross exercise is a conservative dilution simplification. A loss of foundry control also changes operating scope and minority interests and requires a separate transaction model.',
      '## Committee conditions and monitoring',
      f"At the observed price the fund should hold no position and keep Intel on watch. An initiate review requires a price at or below {100*(1-d['assumptions']['initiate_margin_of_safety']):.0f}% of revised base value (currently **${(1-d['assumptions']['initiate_margin_of_safety'])*v['per_share']:.2f}**, an analyst review threshold), positive FCFF supported by filings, and two consecutive quarters of execution evidence. A lower price alone is insufficient. Required evidence: server revenue/pricing remains durable; Foundry losses move toward the base path; external commitments are incremental to Altera; gross capex is consistent with funded customer demand; and no unmodeled share issuance is needed. A downside delay plus funding stress changes WATCH to DO NOT INITIATE until execution and financing are repaired. This is not a short recommendation.",
      'Review at Q3 results scheduled October 29, 2026, then each earnings release and material 8-K. Rebuild if revenue is more than 5% below forecast, annual EBIT margin more than 2 percentage points below base, annual capex more than 3 percentage points above base, new shares more than 2% above the claim bridge, or external Foundry revenue fails to separate Altera reclassification from new orders. Reconcile actual cash, debt, NCI, escrow claims, capex vendor payments and fiscal dates before any initiation. These thresholds are analyst judgments. [Intel earnings-date announcement](https://www.intel.com/content/www/us/en/newsroom/news/corporate/intel-reports-third-quarter-2026-financial-results.html).',
      '## Accounting and provenance checks',
      'Historical income/BS/CF ties: **PASS**. Every annual scenario and stress balance sheet, cash flow, working capital, PP&E, equity and FCFF identity: **PASS**, tolerance $0.00000001bn. Checks raise errors and stop output on failure; negative FCFF remains visible. Minimum cash is funded by explicit new debt, which is displayed. Accounting articulation does not validate business assumptions.',
      table(['Case','Year','BS gap','CF gap'],[[name,str(r['year']),f"{r['checks']['balance_gap']:.10f}",f"{r['checks']['cash_flow_gap']:.10f}"] for name,x in cases.items() for r in x['statements']]),
      f"Inputs SHA256: `{result['inputs_sha256']}`. Engine SHA256: `{result['engine_sha256']}`. Source files are saved under evidence/; see [source register](SOURCES.md), [assumption challenges](ASSUMPTIONS.md), [normalization](NORMALIZATION.md), [readiness audit](READINESS.md) and [reproducibility instructions](README.md).",
      f"**Partner exercise: {result['partner_challenge_status']}.** Sam clarified that the course instructed the AI agent to generate the challenge and response. Pete Meixner is credited as the assigned partner; the wording and model responses are AI-generated, not quotations from Pete. Both tests, responses and evidence that would change the assumptions are recorded in ASSUMPTIONS.md."]
    return '\n\n'.join(lines)+'\n'


def export(d,result):
    out=ROOT/'outputs';out.mkdir(exist_ok=True)
    (out/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    for name,c in result['cases'].items():
        rows=[{k:v for k,v in r.items() if k!='checks'} for r in c['statements']]
        with (out/f'{name}_statements.csv').open('w',newline='',encoding='utf-8') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    (ROOT/'RESULTS.md').write_text(report(d,result),encoding='utf-8')
    # Self-contained offline report with actual HTML tables and no CDN.
    md=report(d,result);chunks=[];intable=False
    def inline(text):
        text=html.escape(text)
        text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',text)
        text=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',text)
        return re.sub(r'`([^`]+)`',r'<code>\1</code>',text)
    for line in md.splitlines():
        if line.startswith('|'):
            if all(c in '|- : ' for c in line):continue
            if not intable:chunks.append('<div class="table"><table>');intable=True
            chunks.append('<tr>'+''.join('<td>'+inline(c.strip())+'</td>' for c in line.strip('|').split('|'))+'</tr>')
            continue
        if intable:chunks.append('</table></div>');intable=False
        if line.startswith('#'):
            n=len(line)-len(line.lstrip('#'));chunks.append(f'<h{n}>'+inline(line[n:].strip())+f'</h{n}>')
        elif line:chunks.append('<p>'+inline(line)+'</p>')
    if intable:chunks.append('</table></div>')
    (ROOT/'report.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Intel | Project 1</title><style>body{font:16px/1.6 system-ui;max-width:1200px;margin:40px auto;padding:0 24px;color:#14283d;background:#f8fafc}h1{font-size:36px}h2{margin-top:42px;border-top:2px solid #bed4e5;padding-top:18px}table{border-collapse:collapse;width:100%;font:14px/1.5 ui-monospace,monospace;background:white}td{padding:9px;border:1px solid #d9e2ec}tr:first-child{background:#173b58;color:white}.table{overflow:auto}p{max-width:100ch}</style><body>'+''.join(chunks)+'</body></html>',encoding='utf-8')
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case',choices=['low','base','high'],default='base')
    p.add_argument('--wacc',type=float,help='Override WACC as decimal, e.g. 0.11')
    p.add_argument('--growth',type=float,help='Override terminal growth as decimal')
    p.add_argument('--price',type=float,help='Override the comparison price; does not replace dated inputs')
    p.add_argument('--export',action='store_true',help='Regenerate all canonical saved outputs; overrides forbidden')
    args=p.parse_args()
    d=load()
    if args.export and any(v is not None for v in [args.wacc,args.growth,args.price]):
        p.error('Do not overwrite canonical outputs with exploratory overrides')
    historical_checks(d)
    b,r=forecast(d,args.case)
    v=value(d,b,r,args.wacc,args.growth)
    price=d['metadata']['market_close'] if args.price is None else args.price
    print(f"Intel | {d['metadata']['valuation_date']} | {args.case} | USD/share")
    print(f"FCFF DCF: ${v['per_share']:.2f}; comparison ${price:.2f}; WACC {v['wacc']:.3%}; g {v['terminal_growth']:.1%}")
    print(f"EV {v['enterprise_value']:.3f}bn; equity {v['equity_value']:.3f}bn; diluted shares {v['diluted_shares']:.9f}bn; TV/EV {v['terminal_share_of_ev']:.1%}")
    print('Year      Revenue        EBIT        FCFF        Cash        Debt      New debt')
    for row in r:
        print(f"{row['year']} {row['revenue']:12.3f}{row['ebit']:12.3f}{row['fcff']:12.3f}{row['cash']:12.3f}{row['debt']:12.3f}{row['new_debt']:12.3f}")
    print('Historical and projected statement checks: PASS')
    if args.export:
        result=run(d);export(d,result)
        print('Saved RESULTS.md, report.html and outputs/ (all cases, sensitivity, reverse DCF and stresses).')


if __name__=='__main__':main()
