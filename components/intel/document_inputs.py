"""Generate visible source/input and assumption registers from the canonical inputs."""
from pathlib import Path
import model

ROOT=Path(__file__).resolve().parent


def main():
    d=model.load();a=d['assumptions']
    lines=['# Source and input register',
      'All sources retrieved/rechecked October 19, 2026. USD billions except prices, EPS and percentages. F = disclosed fact; N = normalization; E = estimate/forecast; O = model output. Raw source HTML is saved locally; table extracts can be read without a browser. Source hashes are in evidence/manifest.json.',
      model.table(['ID','As of / period','Published','Locator','Authoritative source / saved copy'],
        [[key,s['as_of'],s.get('published','market date as shown'),s['locator'],f"[source]({s['url']})"+(f" / [saved](evidence/{s['file']})" if 'file' in s else '')] for key,s in d['sources'].items()]),
      '## Historical and bridge inputs',
      'Every FY2025 number below uses K25. Every June/H1 2026 number uses Q26. These are separate reporting periods. Filing numbers in millions are divided by 1,000. The numeric checks in CHECKS.md read the saved source tables rather than trusting an already-balanced input copy.']
    for title,key,source in [('FY2025 reported','history_2025','K25'),('June 2026 balance sheet / H1 results','june_2026','Q26'),('August offering','offering','OFFER / OPTION'),('AMD peer inputs','amd','AMDK / AMDQ / AMDPRICE')]:
        rows=[]
        for k,v in d[key].items():
            kind='F'
            if k=='h1_revenue_residual':kind='O: consolidated revenue less external components'
            if key=='offering' and k=='net_cash':kind='E: prospectus net proceeds estimate'
            if k=='cash' and key=='amd':kind='O: disclosed cash + short investments'
            if k=='debt' and key=='amd':kind='O: disclosed short + long debt'
            if k=='diluted_claim_shares':kind='E: Q2 weighted dilution as current proxy'
            if k=='employee_dilution':kind='E reserve anchored to aggregate exclusions; employee-only amount not separately disclosed'
            rows.append([k,v,kind,source])
        lines+=['### '+title,model.table(['Input key','Value','Classification','Source IDs'],rows)]
    lines+=['## Provider definitions',
      'PRICE and AMDPRICE use the unadjusted Close column for October 19, 2026; after-hours quotes and adjusted total-return prices are not substituted. The input price does not update automatically. AMD and Intel EV/sales both use price × estimated diluted claims + debt + NCI − unrestricted cash/short investments. These are analyst EV estimates, not a vendor field or conventional basic market capitalization. AMD 1.659bn is a Q2 weighted diluted-share proxy; basic period-end shares are 1.632bn. Intel includes offering, escrow and employee claims. Lease expense is retained in operations; operating lease liabilities are not added as debt in either EV. Finance obligations recognized in disclosed debt remain included.',
      'Sales use the same LTM construction: FY2025 + H1 2026 − H1 2025. EPS uses reported diluted continuing operations, not adjusted EPS. Summing period EPS is approximate because denominators change. AMD annual continuing EPS is 2.61, rather than total EPS 2.65, which includes discontinued operations; H1 continuing EPS is used consistently. Intel losses make P/E not meaningful; the equity multiple is still calculated for the qualified peer.',
      'The DCF bridge differs explicitly from a raw market EV convention: it reserves $5bn operating cash, values strategic equity investments at 75% of book and deducts a minority-value proxy. The peer EV multiple is translated through that DCF bridge for an Intel diagnostic value. Altera and AMD acquisition/disposal perimeters differ; the comparison is contextual, not a comparable-margin valuation.',
      '## Other dated evidence',
      '[Intel Q3 release schedule](https://www.intel.com/content/www/us/en/newsroom/news/corporate/intel-reports-third-quarter-2026-financial-results.html): announced October 6, 2026; results scheduled October 29, after the valuation date. [Intel filings list](https://www.intc.com/filings-reports/all-sec-filings) and latest financial-results page were checked October 19; Q2 remains the latest financial statement release. No unpublished Q3 results are assumed.',
      'Earlier peer-policy record: [September 10 research](../SamStewart/Intel-research/Intel_2026-09-10_peer_PE.md). Historical management execution context: [promise check](../SamStewart/Intel-research/Intel_2026-09-03_promises_check.md) and [research source log](../SamStewart/Intel-research/sources.md). Old quotes and valuations in those documents are not current model inputs.',
      '## Forecasts and outputs',
      'All assumptions and case paths are E, documented in ASSUMPTIONS.md; none is represented as management guidance or a sourced consensus. WACC risk-free rate, beta, ERP, debt cost and target weights are estimates as of the valuation date, not live market observations. All DCF, sensitivity, bridge and reverse-DCF results are O. Base normalization and pro forma reclassification are N; see NORMALIZATION.md.']
    (ROOT/'SOURCES.md').write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
    scalar={
      'tax':('Normalized cash taxes; loss refunds excluded','A 25% marginal rate can differ from jurisdictional cash taxes','Cash-tax guidance, NOL usability and taxable-income geography'),
      'risk_free':('Capital-market assumption retained from earlier DCF exercise; not a verified Treasury quote','4.5% may misstate the dated USD discount base','Dated maturity-matched Treasury yield and valuation redate'),
      'beta':('Analyst 1.3 systematic-risk estimate','Historical or sector beta may not reflect turnaround execution risk','Relevered primary peer beta study with stated window and leverage'),
      'erp':('Analyst 5% USD equity risk premium','Required equity compensation could rise','Dated consistent implied ERP estimate and risk regime'),
      'cost_debt':('6% marginal funding judgment; also applied to forecast opening debt','Net historical interest understates full funding cost; stressed debt may cost more','New bond pricing, credit spreads and capitalized-interest reconciliation'),
      'equity_weight':('85% target capital structure, not market-value weights','Target weights may be unattainable or too debt-heavy/light','Funding plan and sustainable capitalization'),
      'debt_weight':('15% target financing weight','Debt capacity may fall during losses','Leverage, ratings and funding access'),
      'terminal_growth':('3% nominal perpetual growth assumption','Growth cannot outrun long-run market demand indefinitely','Mature demand growth and share durability'),
      'terminal_roic':('12% steady-state incremental return; reinvestment = NOPAT × g / ROIC','Foundry may never earn the assumed return','Sustained mature cash returns on invested capital; test 6-15%'),
      'minimum_operating_cash':('5bn reserve deducted from liquidity; explicit borrowing fills shortfalls','5bn may be inadequate for foundry cyclicality; borrowing may be unavailable','Required liquidity, commitments, covenant and committed-facility evidence'),
      'investment_haircut':('25% discount to 8.410 June strategic investment book','Illiquid stakes may realize less or more; tax leakage uncertain','Recent arm-length marks, ownership rights and realizable after-tax sales'),
      'nci_value_multiplier':('1× estimated valuation-date NCI book as fair-value proxy','Minority factory/subsidiary claim is not necessarily worth book','Payout contracts, project debt, subsidiary prices and independent NCI valuation'),
      'nci_income_share':('10% of forward consolidated NI allocated to NCI; both equity accounts roll','Different subsidiaries can have losses and profit-sharing rights','Segment subsidiary earnings and minority contract allocations'),
      'finance_lease_claim_proxy':('0.133bn undiscounted remaining finance-lease payments from K25 Note 19 used as an existing-claim reserve; October amount is an estimate','Lease commitments changed during 2026; payment outflows are not liability balances','Actual current/noncurrent finance-lease liability and prepaid-capacity treatment'),
      'annual_debt_repayment':('2bn annual repayment, plus 1bn H2; financing only','Debt schedule or refinancing can force different cash needs','Maturities, refinancing commitments and debt covenants'),
      'operating_ca_ratio':('44% of annual revenue for aggregate operating current assets','Tax/other current assets may not move with sales','AR days, inventories, tax receivables and other-asset schedules'),
      'nwc_ratio':('12% of sales for noncash operating NWC; operating CL derived from CA minus NWC','Aggregate target can hide vendor, payroll or incentive timing','Separate AR/inventory/AP days and deferred liability detail'),
      'base_2026_revenue':('62.5bn full-year estimate; 29.705 H1 actual plus 32.795 H2 estimate','Requires H2 demand and supply continuation; no Q3 actual yet','Q3 release and revised guidance'),
      'base_2026_ccpg':('35bn client/network-related product base; H1 CCPG actual 16.604','Client demand may be inventory replenishment or pricing rather than durable units','Unit demand, ASPs, supply and channel inventory'),
      'base_2026_dcai':('24bn server/AI product base; H1 actual 11.314','Server price/mix strength may reverse','Server units, ASPs, hyperscaler orders and competitive share'),
      'base_2026_external_foundry':('1bn external Foundry base; H1 actual 0.467','Altera reclassification can masquerade as new demand','External revenue by source and contracted non-Altera shipments'),
      'base_2026_other':('2.5bn net other/reconciliation revenue; excludes Altera consolidation','Mobileye/other business mix and eliminations are uncertain','Recast other-segment and consolidation bridge'),
      'h2_ebit_margin':('13.5% H2 margin estimate; discrete H1 charges normalized separately','Normalized H1 margin is only about 9.8%; H2 recovery may be optimistic','Reported gross margin, recurring opex and factory cost/yield data'),
      'h2_gross_margin':('43% H2 gross margin estimate','Outsourced mix and early-node costs may prevent recovery','Q3 gross margin and normalized manufacturing charges'),
      'h2_da_ratio':('18% of H2 revenue for D&A','Assets, useful lives and depreciation schedules may differ','Depreciation, amortization, useful-life changes and asset retirements'),
      'h2_capex_ratio':('23% of H2 revenue, gross economic additions','Committed factory spend can exceed ratio assumptions','Gross capex, noncash additions, vendor balances and customer commitments'),
      'annual_intangible_amortization':('0.4bn each year; reduces other long-term assets','A simplified schedule may not match asset-specific lives','Intangible amortization schedule, retirements and acquisitions'),
      'h2_intangible_amortization':('0.469bn H2; judgment equal to H1 0.469 amortization','Amortization need not be even within the year','Updated amortization schedule'),
      'conditional_warrant_shares':('0.241bn contractual maximum in Q26; only control-loss stress','A control event also changes business scope and ownership claims','Actual transaction, net-share/cash settlement election'),
      'conditional_warrant_strike':('$20 contractual strike, Q26 Note 4','Gross exercise with cash is only one settlement method','Actual settlement terms'),
      'initiate_margin_of_safety':('25% discount to revised base value before an initiation review','Price alone is insufficient; uncertainty may require more','Two quarters of execution and acceptable underwriting downside')}
    if set(scalar)!=set(a):raise ValueError('Every scalar assumption requires a challenge entry: '+str(set(a)^set(scalar)))
    case_rules={
      'ccpg_growth':('Client volumes and price/mix recover gradually','Share loss or inventory rebuilding makes growth transitory','Client units/ASPs, channel stock and product launches'),
      'dcai_growth':('Server demand, pricing and product availability determine growth','Competition and price normalization can overwhelm demand','Server units/ASPs, customer concentration and repeat orders'),
      'external_growth':('New external demand grows from a 1bn base','An Altera reclassification is not a new customer win','Committed incremental non-Altera revenue and capacity utilization'),
      'other_growth':('Net other businesses grow without acquisitions','Disposals and mix could break a simple growth path','Subsidiary revenue and elimination schedules'),
      'ccpg_margin':('Product EBIT margin includes manufacturing transfer charges and recurring costs','Higher advanced-node/outsource cost can erase operating leverage','Recurring client gross profit, product cost and R&D'),
      'dcai_margin':('Server mix, pricing and scale improve segment margins','Price competition and higher die/package costs may offset scale','Server segment EBIT, cost per product and sustainable pricing'),
      'foundry_ebit':('Net manufacturing losses recover with yields/utilization; all internal transfer sales eliminated from revenue','Rapid loss reduction and eventual profits are not established by external revenue alone','Node yields, utilization, incremental external commitments and recurring factory EBIT'),
      'net_corporate_cost':('Net corporate, other segment earnings and intercompany profit eliminations; recurring SBC remains a cost','Treating this as net cost can obscure individual subsidiaries and eliminations','Full segment-to-consolidated EBIT reconciliation'),
      'gross_margin':('Presentation envelope for COGS; EBIT is driven by segment margins and factory losses','Gross profit must cover recurring operating costs; it is not an extra EBIT benefit','Gross margin, product mix and OPEX reconciliation'),
      'da_ratio':('D&A intensity declines gradually as installed asset base is utilized','Useful-life extensions can inflate accounting profit without cash improvement','Gross asset additions, depreciation lives, impairment and amortization'),
      'capex_ratio':('Gross economic additions remain above D&A in forecast years; terminal reinvestment uses ROIC','Foundry capital needs may stay high even if external revenue disappoints','Gross spending, committed demand, project schedules and vendor financing')}
    assumptions=['# Assumption and challenge register',
      'Prepared October 19, 2026. **Register author: Codex AI audit, prepared for Sam Stewart.** Prior numerical paths were replaced where necessary for FCFF compliance. No entry below claims to be a past partner conversation. Every independent scalar and scenario driver in inputs.json is listed. Inputs are analyst judgments unless explicitly identified as contractual terms. Evidence is a change criterion, not a claim that the criterion has already been met.',
      '## Scalar decisions',model.table(['Driver','Value','Basis','Challenge','Evidence that changes it'],[[k,a[k],*scalar[k]] for k in a]),
      '## Causal operating paths',
      'Values are ordered 2027, 2028, 2029, 2030, 2031. Growth, margins, D&A and capex ratios are decimals; Foundry EBIT and net corporate cost are USD billions. Cases change demand, manufacturing recovery and spending together; they have no assigned probabilities. No separate total revenue growth or total EBIT margin overrides the segment forecast.']
    for driver,reason in case_rules.items():
        assumptions+=['### '+driver,model.table(['Case','Five-year values','Basis','Challenge','Evidence that changes it'],[[name,str(c[driver]),*reason] for name,c in d['cases'].items()])]
    assumptions+=['## Additional architecture challenges',model.table(['Decision / value','Basis','Challenge','Evidence that changes it'],[
      ['Linear H2 timing, 182-day period','Full H2 estimated movement allocated by elapsed calendar days; offering already completed before valuation','No actual October BS and real cash generation is seasonal','Q3 filing and transaction settlement cash'],
      ['5.498105262bn prospective claims','June common + August offering + full escrow + 70m employee reserve','70m aggregate exclusions do not isolate employee-only claims and may overlap contractual transactions; reserve is explicitly a conservative estimate','Updated cover-page shares, options/RSUs, treasury-method proceeds and escrow settlement'],
      ['Future SBC addback = zero','Treat recurring future awards as cash-equivalent compensation within segment/corporate costs','Continued issuance without a compensation adjustment would cause extra dilution','Cash/equity compensation and net-share reconciliation'],
      ['No new grants, partners, acquisitions, dividends or buybacks','Conservative closed-scope forecast; investments and NCI separated in bridge','Financing events can change cash, ownership and operating scope','Material filings and financing contracts'],
      ['Net operating CL = operating CA minus NWC','Exposes the chosen NWC economics; checks reject negative CL','An accounting identity is not evidence of vendor/payroll behavior','Separate AR, inventory, AP, accrual and tax schedules'],
      ['Year-end DCF; 365-day annual proxy after 2026','Explicit remaining stub plus five full annual periods','Intel fiscal calendars can contain extra weeks; no midyear convention','Exact fiscal cash-flow seasonality and calendar'],
      ['Minority fair value at book; investments at 75% book','Visible provisional bridge, no subsidiary double count','Claim valuation can dominate several dollars per share','Contractual rights, minority transactions, independent subsidiary values']])]
    assumptions+=['## Named audit responses',model.table(['Challenge','Audit author/date','Response / status','What remains'],[
      ['FCFE does not meet required enterprise FCFF architecture','Codex AI, October 19, 2026','Rebuilt FCFF from operating statements; WACC and full claims bridge','Committee must defend return and funding assumptions'],
      ['June opening BS cannot silently become January 2027','Codex AI, October 19, 2026','Added whole H2 forecast and elapsed/remaining valuation-date bridge','Q3 actual replaces the linear estimate'],
      ['Cash, investments, NCI and escrow claims were incomplete','Codex AI, October 19, 2026','Separated restricted/operating cash, investment haircut, minority proxy and diluted settlement claims','Actual claim fair values remain uncertain'],
      ['Perpetual growth requires reinvestment','Codex AI, October 19, 2026','Terminal FCFF uses NOPAT × (1 - g/ROIC)','Long-run ROIC needs evidence'],
      ['Two historical peer P/E ratios do not validate Intel earnings','Codex AI, October 19, 2026','Added consistent EV/sales; updated continuing-earnings P/E; Intel P/E remains NM','Qualified peer reference, not direct fair value'],
      ['Downside must expose funding and alter the decision','Codex AI, October 19, 2026','Delay plus capital stress retains negative FCFF and shows new debt; action becomes do not initiate','Borrowing availability and persistent low terminal returns']]),
      '## Weeks 5-6 fresh-eyes exercise — assigned partner Pete Meixner']
    if not d['partner_challenges']:
        assumptions+=['**MISSING.** Add the course challenge exercise and its authorship, partner credit, driver, challenge, response and change evidence.']
    else:
        assumptions+=['Sam clarified that the course instructed the AI agent to generate its own questioned driver, challenge and response. **Assigned partner: Pete Meixner**, as supplied by Sam. The following content was generated by AI for that exercise on October 19, 2026; it is not quoted feedback from Pete and is not backdated to an undocumented lab meeting.',
          model.table(['Partner credit','Exercise / preparation date','Driver value','Challenge','Response and result','Evidence that changes it'],[[c[k] for k in ['challenger','lab_date','driver','challenge','response','evidence_that_changes_it']] for c in d['partner_challenges']])]
    (ROOT/'ASSUMPTIONS.md').write_text('\n\n'.join(assumptions)+'\n',encoding='utf-8')
    # Entire reported history is visible as well as raw numeric inputs.
    h=d['history_2025'];q=d['june_2026'];bridge=model.bridge_2026(d)
    hist=['# Historical anchor and normalized operating base',
      'Filing facts: FY2025 10-K (filed January 23, 2026) and H1/June 2026 10-Q (filed July 24, 2026). USD billions. Detailed field values and source IDs are in SOURCES.md. These facts are visible without executing code.',
      model.table(['Income measure','FY2025 F','H1 2026 F'],[
      ['Revenue',h['revenue'],q['h1_revenue']],['Reported EBIT',h['ebit'],q['h1_ebit']],
      ['Restructuring / other',h['restructuring'],q['h1_restructuring']],['Consolidated NI',h['net_income'],q['h1_net_income']],
      ['Depreciation',h['depreciation'],q['h1_depreciation']],['Amortization',h['amortization'],q['h1_amortization']]]),
      model.table(['Balance sheet line','FY2025 F','June 2026 F'],[[k,h[k],q[k]] for k in ['cash','short_investments','ar','inventory','other_ca','ppe','equity_investments','goodwill','intangibles','other_lta','assets','ap','accrued_comp','short_debt','long_debt','other_ltl','nci','equity']]),
      'FY2025 other current liabilities 14.600 plus tax payable 0.604 = 15.204 on the comparative Q2 presentation. June other current liabilities total 21.178; June current tax is included within this aggregate, not added again.',
      model.table(['Cash-flow line','FY2025 F','H1 2026 F'],[['CFO',h['cfo'],q['h1_cfo']],['CFI',h['cfi'],q['h1_cfi']],['CFF',h['cff'],q['h1_cff']],['Beginning CF cash',h['cash_start'],q['h1_cash_restricted_start']],['Ending cash including restricted',h['cash_restricted_end'],q['h1_cash_restricted_end']]]),
      model.table(['Operating base adjustment','FY2025 N','2026 N/E'],[
        ['Reported EBIT plus H1/annual restructuring',h['ebit']+h['restructuring'],q['h1_ebit']+q['h1_restructuring']],
        ['H2 estimated revenue','not applicable',bridge['h2']['revenue']],
        ['H2 estimated EBIT','not applicable',bridge['h2']['ebit']],
        ['Full-year normalized EBIT',h['ebit']+h['restructuring'],bridge['normalized_2026_ebit']],
        ['2026 full-year post-Altera revenue base','not a comparable perimeter',a['base_2026_revenue']]]),
      'See NORMALIZATION.md for treatment of gains, escrow marks, capital-spending definitions, taxes and basis changes. Normalized 2026E is a forecast operating base, not a completed audited year. Historical 2025 full income-statement inputs (including tax/nonoperating lines) are in SOURCES.md and checked against the filing. No fabricated complete historical carve-out is used.']
    (ROOT/'HISTORY.md').write_text('\n\n'.join(hist)+'\n',encoding='utf-8')
    print('Generated SOURCES.md, ASSUMPTIONS.md and HISTORY.md; every scalar assumption has a challenge entry.')


if __name__=='__main__':main()
