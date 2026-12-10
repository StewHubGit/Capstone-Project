"""Independent filing spot/tie checks and deliberate failure tests. Standard library only."""
import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path
import re
import sys
import model
from extract_evidence import Tables, main as extract

ROOT=Path(__file__).resolve().parent


def number(s):
    s=s.strip().replace(',','').replace(' ','').replace('$','')
    if s in ('—','–','-'):return 0.0
    if s.startswith('(') and s.endswith(')'):s='-'+s[1:-1]
    try:return float(s)
    except ValueError:return None


def evidence_checks(d):
    extract()
    audited=[]
    def check(file,label,expected,column=0,scale=1000):
        rows=(ROOT/'evidence'/file).read_text(encoding='utf-8').splitlines()
        matches=[]
        for row in rows:
            cells=row.split(' | ')
            if cells[0]!=label:continue
            values=[v for c in cells[1:] if (v:=number(c)) is not None]
            if len(values)>column:matches.append(values[column]/scale)
        if not any(abs(x-expected)<1e-8 for x in matches):
            raise ValueError(f'SOURCE MISMATCH: {file} / {label} / column {column}: expected {expected}, found {matches}')
        audited.append([file,label,column+1,expected,'PASS'])
    k='intel_2025_10k.tables.txt';q='intel_q2_2026.tables.txt'
    km={
      'revenue':'Net revenue','cost_of_sales':'Cost of sales','gross_profit':'Gross profit',
      'rd':'Research and development','sga':'Marketing, general, and administrative',
      'restructuring':'Restructuring and other charges','ebit':'Operating income (loss)',
      'investment_gains':'Gains (losses) on equity investments, net','interest_and_other':'Interest and other, net',
      'pretax':'Income (loss) before taxes','tax':'Provision for (benefit from) taxes',
      'net_income':'Net income (loss)','nci_income':'Less: net income (loss) attributable to non-controlling interests',
      'parent_income':'Net income (loss) attributable to Intel','depreciation':'Depreciation',
      'amortization':'Amortization of intangibles','cfo':'Net cash provided by (used for) operating activities',
      'cfi':'Net cash provided by (used for) investing activities','cff':'Net cash provided by (used for) financing activities',
      'cash_start':'Cash and cash equivalents, beginning of period',
      'cash_restricted_end':'Cash, cash equivalents, and restricted cash, end of period',
      'cash':'Cash and cash equivalents','short_investments':'Short-term investments',
      'ar':'Accounts receivable, net','inventory':'Inventories','other_ca':'Other current assets',
      'ppe':'Property, plant and equipment, net','equity_investments':'Equity investments',
      'goodwill':'Goodwill','intangibles':'Identified intangible assets, net','other_lta':'Other long-term assets',
      'assets':'Total assets','ap':'Accounts payable','accrued_comp':'Accrued compensation and benefits',
      'short_debt':'Short-term debt','tax_payable':'Income taxes payable','other_cl':'Other accrued liabilities',
      'long_debt':'Debt','other_ltl':'Other long-term liabilities','nci':'Non-controlling interests',
      'equity':"Total Intel stockholders' equity"}
    for key,label in km.items():check(k,label,d['history_2025'][key])
    check(k,'Additions to property, plant and equipment',-d['history_2025']['capex_investing'])
    # The same filing has a second PP&E cash outflow in financing activities.
    check(k,'Additions to property, plant and equipment',-d['history_2025']['capex_vendor_payments'])
    check(k,'Interest expense',-d['history_2025']['interest_expense'])
    check(k,'Finance lease payments',d['assumptions']['finance_lease_claim_proxy'],6)
    for key in ['cash','short_investments','ar','inventory','other_ca','equity_investments','goodwill','intangibles','other_lta','assets','ap','accrued_comp','short_debt','other_cl','long_debt','other_ltl','nci','equity']:
        check(q,km[key],d['june_2026'][key])
    ppe_label=next(x.split(' | ')[0] for x in (ROOT/'evidence'/q).read_text(encoding='utf-8').splitlines() if x.startswith('Property, plant, and equipment, net of accumulated'))
    check(q,ppe_label,d['june_2026']['ppe'])
    for key,label,col in [
      ('h1_revenue','Net revenue',2),('h1_ebit','Operating income (loss)',2),
      ('h1_restructuring','Restructuring and other charges',2),('h1_net_income','Net income (loss)',2),
      ('h1_2025_revenue','Net revenue',3),('h1_depreciation','Depreciation',0),
      ('h1_amortization','Amortization of intangibles',0),
      ('h1_cfo',km['cfo'],0),('h1_cfi',km['cfi'],0),('h1_cff',km['cff'],0),
      ('h1_cash_restricted_start','Cash, cash equivalents, and restricted cash, beginning of period',0),
      ('h1_cash_restricted_end','Cash, cash equivalents, and restricted cash, end of period 1',0),
      ('h1_escrow_loss','Mark-to-market (gains) losses on Escrowed Shares',0)]:
        check(q,label,d['june_2026'][key],col)
    a=d['amd'];ak='amd_2025_10k.tables.txt';aq='amd_q2_2026.tables.txt'
    check(ak,'Net revenue',a['fy2025_revenue'])
    check(aq,'Net revenue',a['h12026_revenue'],2)
    check(aq,'Net revenue',a['h12025_revenue'],3)
    check(ak,'Earnings from continuing operations - diluted',a['fy2025_continuing_eps'],scale=1)
    check(aq,'Diluted earnings from continuing operations',a['h12026_continuing_eps'],2,1)
    check(aq,'Diluted earnings from continuing operations',a['h12025_continuing_eps'],3,1)
    check(aq,'Diluted',a['diluted_claim_shares'])
    check(aq,'Basic',a['basic_shares'])
    for f,price in [('intc_prices.tables.txt',d['metadata']['market_close']),('amd_prices.tables.txt',a['price'])]:
        check(f,'Oct 19, 2026',price,3,1)
    # Independent aggregate extraction for AMD EV cash/debt.
    def first_value(label):
        for line in (ROOT/'evidence'/aq).read_text(encoding='utf-8').splitlines():
            cells=line.split(' | ')
            if cells[0]==label:
                return next(v for c in cells[1:] if (v:=number(c)) is not None)/1000
        raise ValueError(label)
    model.close('AMD cash aggregation',first_value('Cash and cash equivalents')+first_value('Short-term investments'),a['cash'])
    model.close('AMD debt aggregation',first_value('Current portion of long-term debt, net')+first_value('Long-term debt, net'),a['debt'])
    return audited


def must_fail(name,fn,records):
    try:fn()
    except ValueError as e:records.append([name,'PASS: refused invalid model',str(e)])
    else:raise AssertionError(name+' did not fail loudly')


def main():
    d=model.load();audited=evidence_checks(d);result=model.run(d)
    records=[]
    changed=copy.deepcopy(d);changed['history_2025']['revenue']+=0.1
    must_fail('Filing base revenue deliberately changed',lambda:model.historical_checks(changed),records)
    b,rows=model.forecast(d)
    changed=copy.deepcopy(rows[0]);changed['cash']+=0.01
    must_fail('Forecast cash deliberately corrupted',lambda:model.check_row(changed,b['h2']),records)
    changed=copy.deepcopy(rows[0]);changed['cfo']+=0.01
    must_fail('Cash-flow line deliberately corrupted',lambda:model.check_row(changed,b['h2']),records)
    must_fail('Growth equals WACC',lambda:model.value(d,b,rows,0.03,0.03),records)
    altered=copy.deepcopy(d);altered['assumptions']['annual_debt_repayment']=0
    _,no_repayment=model.forecast(altered)
    for original,modified in zip(rows,no_repayment):
        model.close('FCFF independent of debt repayment',original['fcff'],modified['fcff'])
    records.append(['Financing invariance','PASS','FCFF unchanged by zero debt repayment in all five years'])
    model.close('DCF reverse price',result['reverse_dcf']['reproduced_price'],d['metadata']['market_close'])
    records.append(['Reverse DCF solve','PASS','Reproduces observed price; required margin exceeds gross margin and is flagged infeasible'])
    if not result['cases']['low']['valuation']['per_share'] < result['cases']['base']['valuation']['per_share'] < result['cases']['high']['valuation']['per_share']:
        raise AssertionError('Causal case ordering')
    if result['stress']['Foundry_delay_and_capacity_spend']['valuation']['total_new_debt']<=0:
        raise AssertionError('Financing stress did not expose borrowing')
    if not any(r['fcff']<0 for r in result['stress']['Foundry_delay_and_capacity_spend']['statements']):
        raise AssertionError('Downside negative FCFF missing')
    records.append(['Downside stress','PASS','Signed losses retained; minimum cash funded with visible borrowing'])
    # A wider minority claim must lower parent value by its exact bridge amount.
    altered=copy.deepcopy(d);altered['assumptions']['nci_value_multiplier']=2
    original=model.value(d,b,rows);changed=model.value(altered,b,rows)
    model.close('NCI bridge sensitivity',original['equity_value']-changed['equity_value'],original['nci_value_proxy'])
    records.append(['Minority bridge','PASS','Doubling NCI value reduces parent value by one original minority claim'])
    terminal_stress=result['stress']['Persistent_low_terminal_returns']['valuation']
    base=result['cases']['base']['valuation']
    model.close('Terminal-return stress isolates explicit cash flows',terminal_stress['pv_explicit'],base['pv_explicit'])
    model.close('Halving ROIC doubles reinvestment at fixed growth',terminal_stress['terminal_reinvestment'],2*base['terminal_reinvestment'])
    if not terminal_stress['per_share'] < base['per_share']:
        raise AssertionError('Lower terminal capital returns must lower value at fixed cash flows and growth')
    records.append(['Week 6 terminal-return challenge','PASS','6% ROIC doubles reinvestment, lowers value, and leaves explicit cash-flow PV unchanged'])
    # A cash-flow loss must not be replaced with a positive fabricated FCFF path.
    for case in result['cases'].values():
        for row in case['statements']:
            if row['checks']['status']!='PASS':raise AssertionError('Statement checks')
    manifest=[]
    for path in sorted((ROOT/'evidence').glob('*.html')):
        manifest.append({'file':path.name,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'retrieved':'2026-10-19'})
    (ROOT/'evidence'/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    body=f'# Verification record\n\nExecuted {datetime.now().astimezone().isoformat(timespec="seconds")} with Python {sys.version.split()[0]}; standard library only.\n\n'
    body+=model.table(['Test','Result','Evidence'],records)
    body+='\n\n## Primary-source numeric audit\n\nEach entry reads the saved source table, selects the stated numeric column, converts millions to billions (prices and EPS stay in dollars), and compares with the input file. All historical statement subtotals and restricted-cash bridges are also reconciled in the engine. Narrative share/escrow/offering terms have separate locators in SOURCES.md.\n\n'
    body+=model.table(['Source table file','Exact row label','Numeric column','Input value','Status'],audited)
    body+='\n\nSource snapshot hashes: [manifest](evidence/manifest.json). Saved results contain input/engine hashes. This verifies arithmetic, provenance and failure behavior; it does not validate forecasts. Weeks 5–6 challenge authorship and assigned-partner credit are documented in ASSUMPTIONS.md under the clarified course instructions.\n'
    (ROOT/'CHECKS.md').write_text(body,encoding='utf-8')
    print(f'PASS: {len(audited)} source comparisons, historical and all projected ties, {len(records)} adversarial/economic tests.')


if __name__=='__main__':main()
