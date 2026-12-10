"""Extended Project 1 validation. Never runs the pending human NWC test."""
import contextlib
import copy
from datetime import datetime,timezone
import hashlib
from html.parser import HTMLParser
import importlib.util
import io
import json
from pathlib import Path
import re
import model

ROOT=Path(__file__).resolve().parent
V=ROOT/'validation'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def bridge_check(v):
    expected=(v['enterprise_value']+v['excess_cash']+v['investments_after_haircut']
              -v['debt']-v['nci_value_proxy']-v['finance_lease_claim_proxy']+v['warrant_exercise_cash'])
    model.close('Independent EV-to-equity ledger',v['equity_value'],expected)
    model.close('Per-share denominator ledger',v['per_share'],max(0,expected)/v['diluted_shares'])


class InlineFacts(HTMLParser):
    """Separate XBRL reader; does not use the engine's table extraction."""
    def __init__(self):
        super().__init__();self.contexts={};self.facts=[];self.ctx=None;self.date_tag=None;self.fact=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='xbrli:context':
            self.ctx={'id':a['id'],'dimensioned':False};self.contexts[a['id']]=self.ctx
        if self.ctx is not None:
            if tag.startswith('xbrldi:'):self.ctx['dimensioned']=True
            if tag in ('xbrli:instant','xbrli:startdate','xbrli:enddate'):self.date_tag=tag.split(':')[1]
        if tag=='ix:nonfraction':self.fact={'attrs':a,'text':[]}
    def handle_data(self,text):
        if self.ctx is not None and self.date_tag:self.ctx[self.date_tag]=text.strip()
        if self.fact is not None:self.fact['text'].append(text)
    def handle_endtag(self,tag):
        if tag=='xbrli:context':self.ctx=None
        if tag in ('xbrli:instant','xbrli:startdate','xbrli:enddate'):self.date_tag=None
        if tag=='ix:nonfraction' and self.fact is not None:
            a=self.fact['attrs'];raw=''.join(self.fact['text']).replace(',','').strip()
            try:value=float(raw)*10**int(a.get('scale',0))*(-1 if a.get('sign')=='-' else 1)
            except ValueError:self.fact=None;return
            self.facts.append({'name':a.get('name',''),'context':a.get('contextref'),'unit':a.get('unitref'),'value':value})
            self.fact=None


def independent_source(d):
    path=ROOT/'evidence'/'intel_q2_2026.html'
    reader=InlineFacts();reader.feed(path.read_text(encoding='utf-8'))
    evidence=[]
    for concept,key in [('CashAndCashEquivalentsAtCarryingValue','cash'),('AvailableForSaleSecuritiesDebtSecuritiesCurrent','short_investments')]:
        matches=[f for f in reader.facts if f['name'].split(':')[-1]==concept
          and reader.contexts.get(f['context'],{}).get('instant')=='2026-06-27'
          and not reader.contexts[f['context']]['dimensioned']]
        if not matches:raise ValueError('Missing consolidated June XBRL concept '+concept)
        values=set(f['value']/1e9 for f in matches)
        if len(values)!=1:raise ValueError('Conflicting inline facts '+concept)
        value=values.pop();model.close('XBRL source '+key,value,d['june_2026'][key])
        evidence.append({'concept':concept,'date':'2026-06-27','unit':'USD billions after XBRL scale conversion','value':value,'context':matches[0]['context']})
    liquid=sum(x['value'] for x in evidence)
    model.close('Unrestricted liquidity source definition',liquid,29.727)
    # Filing cash-flow cash includes restricted cash; BS unrestricted cash does not.
    model.close('Restricted-cash definition',13.597-0.723,evidence[0]['value'])
    return {'status':'PASS','source':'Q26 / Notes 5 and statements pp. 5-6','raw_html_sha256':sha(path),
            'method':'Independent inline-XBRL concepts, consolidated instant contexts, explicit scaling; no shared table parser',
            'facts':evidence,'unrestricted_liquidity_bn':liquid,
            'definition':'Cash + liquid short-term investments = 29.727; exclude 0.723 restricted cash in other assets; do not substitute 13.597 cash-flow cash for 12.874 balance-sheet unrestricted cash.'}


def known_answers(d):
    fixture=json.loads((V/'training_expected_capture.json').read_text(encoding='utf-8'))
    path=ROOT.parent/'proforma.py'
    if not path.exists():path=ROOT.parent/'Coursework_Intel/proforma.py'
    spec=importlib.util.spec_from_file_location('abg_training',path)
    training=importlib.util.module_from_spec(spec);spec.loader.exec_module(training)
    rows=training.project();training.assert_balanced(rows)
    results=[]
    for year,expected in fixture['expected'].items():
        for key,target in expected.items():
            actual=rows[int(year)][key]
            if abs(actual-target)>0.051:raise AssertionError(f'ABG {year} {key}: {actual} vs {target}')
            results.append([year,key,target,round(actual,5),'PASS at published-display precision'])
    output=io.StringIO()
    with contextlib.redirect_stdout(output):training.value_equity(rows)
    for label,key in [('Equity value (USD millions)','equity_value'),('Value per share','per_share')]:
        match=re.search(re.escape(label)+r':\s*\$?([\d,.]+)',output.getvalue())
        if not match:raise ValueError('Missing training valuation output '+label)
        actual=float(match[1].replace(',',''))
        model.close('ABG '+key,actual,fixture[key]);results.append(['value',key,fixture[key],actual,'PASS'])
    # A separate exact FCFF case verifies the production valuation function.
    toy=copy.deepcopy(d);toy['assumptions']['minimum_operating_cash']=0;toy['assumptions']['finance_lease_claim_proxy']=0
    toy_bridge={'stub_years':0,'remaining_h2_fraction':0,'h2':{'fcff':0},
      'valuation_bs_estimate':{'cash':0,'equity_investments':0,'debt':0,'nci':0}}
    toy_rows=[{'fcff':10,'nopat':10,'revenue':100,'new_debt':0} for _ in range(5)]
    answer=model.value(toy,toy_bridge,toy_rows,discount=0.10,growth=0)
    # Constant perpetual FCFF 10 / discount rate 0.10 = EV 100, independent of code.
    model.close('Synthetic level perpetuity EV',answer['enterprise_value'],100)
    return {'training_reconciliation':'PASS against previously captured answers; original weekly-starter key provenance pending',
      'original_published_key_verified':False,'reference':fixture['reference'],'training_code_sha256':sha(path),
      'reconciliation':results,'synthetic_fcff_known_answer':{'status':'PASS','independent_math':'10 / 0.10 = 100 USD bn EV','engine_ev_bn':answer['enterprise_value'],
      'limitation':'Synthetic exact case supplements, but does not authenticate, the original weekly-starter answer key.'}}


def directional(d):
    path=V/'ai_directional_precommit.json'
    record=json.loads(path.read_text(encoding='utf-8'))
    # The original Windows writer normalized newlines on disk after hashing its
    # LF text. Preserve the original record/digest; validate canonical LF text.
    committed_digest=hashlib.sha256(path.read_text(encoding='utf-8').encode('utf-8')).hexdigest()
    if committed_digest!=path.with_suffix('.sha256').read_text().strip():raise ValueError('AI precommit canonical-text hash mismatch')
    if sha(ROOT/'model.py')!=record['engine_sha256'] or sha(ROOT/'inputs.json')!=record['inputs_sha256']:
        raise ValueError('Canonical inputs/engine changed since AI precommit; create a new prospective test, never rewrite a past precommit')
    started=datetime.now(timezone.utc).isoformat()
    b,r=model.forecast(d);base=model.value(d,b,r)
    changed=copy.deepcopy(d);changed['assumptions']['investment_haircut']=record['new_value']
    cb,cr=model.forecast(changed);new=model.value(changed,cb,cr)
    model.close('Investment haircut must not alter EV',base['enterprise_value'],new['enterprise_value'])
    for x,y in zip(r,cr):model.close('Investment haircut must not alter FCFF',x['fcff'],y['fcff'])
    expected_delta=-b['valuation_bs_estimate']['equity_investments']*(record['new_value']-record['old_value'])
    model.close('Investment haircut equity effect',new['equity_value']-base['equity_value'],expected_delta)
    if new['per_share']>=base['per_share']:raise AssertionError('Investment haircut sign error')
    return {'status':'PASS','author':'AI, not human AI-off','precommit_sha256':committed_digest,
      'hash_convention':'SHA256 of UTF-8 text with LF newlines, as printed before execution; original precommit retained',
      'precommit_file_sha256':sha(path),'precommit_timestamp':record['recorded_at_utc'],
      'execution_started_utc':started,'old_input':record['old_value'],'new_input':record['new_value'],'units':record['units'],
      'expected':record['expected_directions'],'actual':{'enterprise_value':'unchanged','annual_fcff':'unchanged','parent_equity_value':'decrease','per_share_value':'decrease'},
      'old_per_share_usd':base['per_share'],'new_per_share_usd':new['per_share'],
      'equity_delta_bn':new['equity_value']-base['equity_value'],'decision_effect':'Watch/defer unchanged',
      'failure_diagnosis_or_no_change_reason':'No failure. Operating FCFF and EV do not change because the haircut applies only to a nonoperating asset in the equity bridge.'}


def dcf_and_bridge(d):
    checks=[];sensitivity=[]
    for case in ['low','base','high']:
        b,r=model.forecast(d,case)
        for g in [0.02,0.025,0.03,0.035,0.04]:
            previous=None
            for w in [0.08,0.09,0.10025,0.11,0.12]:
                v=model.value(d,b,r,w,g);bridge_check(v)
                if previous is not None and v['per_share']>=previous:raise AssertionError('WACC monotonicity '+case)
                sensitivity.append([case,w,g,v['per_share']]);previous=v['per_share']
        # Growth benefits value under adequate incremental returns. Do not claim
        # it must always do so when reinvestment earns less than the discount rate.
        for w in [0.08,0.09,0.10025,0.11]:
            values=[model.value(d,b,r,w,g)['per_share'] for g in [0.02,0.025,0.03,0.035,0.04]]
            if any(y<=x for x,y in zip(values,values[1:])):raise AssertionError('Growth monotonicity '+case)
        checks.append([case,'PASS','WACC up => value down; growth up => value up where terminal ROIC exceeds WACC; every EV bridge reconciles'])
    b,r=model.forecast(d)
    for title,w,g in [('WACC = g',0.03,0.03),('WACC below g',0.02,0.03),('negative g',0.10,-0.01),('g = ROIC',0.15,0.12)]:
        try:model.value(d,b,r,w,g)
        except ValueError as e:checks.append([title,'PASS: refused',str(e)])
        else:raise AssertionError('Invalid DCF accepted: '+title)
    bad=copy.deepcopy(r);bad[-1]['nopat']=0
    try:model.value(d,b,bad)
    except ValueError as e:checks.append(['Nonpositive terminal earnings','PASS: refused',str(e)])
    else:raise AssertionError('Invalid terminal earnings accepted')
    base=model.value(d,b,r)
    corrupt=copy.deepcopy(base);corrupt['equity_value']+=base['nci_value_proxy'];corrupt['per_share']=corrupt['equity_value']/corrupt['diluted_shares']
    # Omitting minority ownership still permits perfectly balanced statements.
    for row in r:
        if row['checks']['status']!='PASS':raise AssertionError('Precondition accounting')
    try:bridge_check(corrupt)
    except ValueError as e:checks.append(['Highest-risk silent failure: omitted NCI deduction','PASS: detected',str(e)])
    else:raise AssertionError('Balanced model allowed incorrect ownership bridge')
    conditional=model.value(d,b,r,conditional=True);bridge_check(conditional)
    model.close('Warrant gross exercise funding',conditional['equity_value']-base['equity_value'],d['assumptions']['conditional_warrant_shares']*d['assumptions']['conditional_warrant_strike'])
    model.close('Warrant share count',conditional['diluted_shares']-base['diluted_shares'],d['assumptions']['conditional_warrant_shares'])
    return {'status':'PASS','checks':checks,'grid':sensitivity,
      'economic_qualification':'Growth monotonicity is conditional on incremental returns. At 6% ROIC below a 10.025% WACC, growth can destroy value; do not force a universally increasing-growth rule.'}


def peers(d):
    c=model.comparables(d);p=d['amd'];b=model.bridge_2026(d)['valuation_bs_estimate']
    model.close('AMD LTM sales denominator',c['amd_ltm_revenue'],34.639+21.789-15.123)
    model.close('AMD continuing diluted EPS denominator',c['amd_ltm_continuing_eps'],2.61+2.22-0.91)
    model.close('AMD EV definition',c['amd_enterprise_value'],p['price']*p['diluted_claim_shares']+p['debt']-p['cash'])
    model.close('Intel EV definition',c['intel_diluted_claim_ev'],d['metadata']['market_close']*model.shares(d)+b['debt']+d['assumptions']['finance_lease_claim_proxy']+b['nci']-b['cash'])
    if c['intel_reported_pe'] is not None:raise AssertionError('Negative Intel EPS must not produce a meaningful positive P/E')
    policy=ROOT.parent/'SamStewart'/'Intel-research'/'Intel_2026-09-10_peer_PE.md'
    if not policy.exists():raise ValueError('Missing retained prior policy')
    return {'status':'PASS with explicit qualifications','policy_date':'2026-09-10','policy_file':str(policy.relative_to(ROOT.parent)),
      'policy_sha256':sha(policy),'calculation_date':'2026-10-19','price_basis':'same-date unadjusted USD close',
      'ev_definition':'price x estimated diluted claims + borrowing/finance claims + NCI - unrestricted cash/short-term investments; operating leases remain operating; no strategic-investment deduction in either raw comp EV',
      'equity_multiple':'price / LTM reported continuing diluted EPS; Intel NM due to losses',
      'qualifications':['AMD is fabless vs Intel integrated manufacturing','LTM EPS sums period ratios with different share denominators','Altera/AMD disposal/acquisition perimeters differ','AMD weighted Q2 diluted shares are a current-claim proxy','Intel finance-lease claim is a disclosed-basis reserve, not an October liability fact','Qualified peers are contextual; no mechanical averaging']}


def human_record(d):
    sealed=V/'human_prediction_sealed.json';result_path=V/'human_changed_input_result.json'
    if not sealed.exists() or not result_path.exists():
        return {'status':'PENDING human prediction/attestation and first execution; this suite does not execute an unsealed test'}
    digest=sha(sealed)
    if digest!=sealed.with_suffix('.sha256').read_text().strip():raise ValueError('Human precommit SHA256 mismatch')
    result=json.loads(result_path.read_text(encoding='utf-8'));record=json.loads(sealed.read_text(encoding='utf-8'))
    if result['precommit_sha256']!=digest:raise ValueError('Human first-run result references a different precommit')
    if record.get('ai_off_attestation') is not True:raise ValueError('Missing human AI-off attestation')
    if datetime.fromisoformat(result['executed_at_utc'])<=datetime.fromisoformat(record['precommit_timestamp_utc']):
        raise ValueError('Human first execution must follow the sealed prediction')
    if sha(ROOT/'inputs.json')!=record['inputs_sha256'] or sha(ROOT/'model.py')!=record['engine_sha256']:
        raise ValueError('Human record belongs to a different input/engine version')
    prediction=record['human_prediction_verbatim']
    if hashlib.sha256(prediction.encode('utf-8')).hexdigest()!=record['human_prediction_text_sha256']:
        raise ValueError('Human prediction text changed')
    # This is a replay only AFTER the actual first-run precommit has been proven.
    b,r=model.forecast(d);base=model.value(d,b,r)
    altered=copy.deepcopy(d);altered['assumptions']['nwc_ratio']=record['new_value']
    cb,cr=model.forecast(altered);changed=model.value(altered,cb,cr)
    actual=result['actual_outputs']
    model.close('Locked human replay baseline',base['per_share'],actual['old_value_per_share_usd'])
    model.close('Locked human replay changed case',changed['per_share'],actual['new_value_per_share_usd'])
    for row,saved in zip(cr,actual['annual_fcff']):model.close('Locked human annual replay',row['fcff'],saved['new_fcff_bn'])
    model.close('Locked human terminal prediction',base['terminal_value'],changed['terminal_value'])
    cash_loss=actual['base_valuation_cash_bn']-actual['changed_valuation_cash_bn']
    stub_loss=-actual['pv_remaining_2026_stub_change_bn'];explicit_loss=-actual['pv_explicit_fcff_change_bn']
    model.close('Locked human value-loss decomposition',cash_loss+stub_loss+explicit_loss,-actual['equity_value_change_bn'])
    lines=['# Locked Changed-Input Record — human prediction',
      '**Complete: prediction recorded before execution; human AI-off authorship confirmed.** Prediction author: Sam Stewart. AI-assisted background preparation is separately disclosed; AI did not write the prediction. The text is preserved verbatim below.',
      model.table(['Record field','Value'],[
        ['Input / units','Operating NWC / annual revenue, decimal fraction; 12% to 14%, +2 percentage points'],
        ['Old / new',f"{record['old_value']} / {record['new_value']}"],
        ['Human AI-off confirmation','User answered Yes to the direct authorship/AI-off question'],
        ['Precommit UTC',record['precommit_timestamp_utc']],['First execution UTC',result['executed_at_utc']],
        ['Precommit SHA256',digest],['Canonical input SHA256',record['inputs_sha256']],['Valuation engine SHA256',record['engine_sha256']],
        ['First-run script SHA256',record['runner_sha256']],['Hash convention','SHA256 of original sealed file bytes; digest in sidecar/result, not recursively inside the sealed file'],
        ['Version control','Timestamped SHA256 precommit retained; no Git commit is claimed']]),
      '## Expected versus actual',model.table(['Output','Human pre-run expectation','Actual result','Assessment'],[
        ['Annual FCFF','Lower each forecast year','Lower in all five years','Match'],
        ['H2 NWC step-up','About $1.25bn',f"${actual['h2_extra_nwc_bn']:.3f}bn",'Match'],
        ['Explicit-period PV loss','About $0.45bn',f'${explicit_loss:.6f}bn','Consistent with estimate'],
        ['Total equity-value loss','About $1.7bn',f"${-actual['equity_value_change_bn']:.6f}bn",'Consistent with estimate'],
        ['Terminal value','Little to no change','Unchanged','Match'],
        ['Value/share','$24.50-$24.70, down from about $24.99',f"${actual['old_value_per_share_usd']:.5f} to ${actual['new_value_per_share_usd']:.5f}",'Inside predicted range'],
        ['Committee action','Watch/defer unchanged',actual['decision_effect'],'Match']]),
      model.table(['Year','Base FCFF ($bn)','Changed FCFF ($bn)','Change ($bn)'],[[x['year'],f"{x['old_fcff_bn']:.6f}",f"{x['new_fcff_bn']:.6f}",f"{x['change_fcff_bn']:.6f}"] for x in actual['annual_fcff']]),
      '## Diagnosis and no-change reason',result['failure_diagnosis_or_no_change_reason'],
      f"Per-share change is ${actual['per_share_change_usd']:.6f} ({actual['per_share_percent_change']:.3%}). The equity-value loss decomposes into ${cash_loss:.6f}bn less estimated valuation-date cash, ${stub_loss:.6f}bn lower PV of remaining-2026 FCFF, and ${explicit_loss:.6f}bn lower PV of the five annual cash flows. The full $1.25bn H2 working-capital step is split across elapsed cash and remaining-period cash flow, avoiding double counting. The 2026 effect exceeds the five-year explicit effect, as predicted.",
      'The base assumption remains 12%; the 14% case is a controlled sensitivity, not a new observed Intel fact. The structural caveat about fixed operating assets and less operating-liability financing is retained.',
      '## Verbatim human prediction','\n'.join('> '+line for line in prediction.splitlines()),
      '## Evidence files','[Sealed precommit](human_prediction_sealed.json), [SHA256 sidecar](human_prediction_sealed.sha256), [first-run actuals](human_changed_input_result.json), [original received prediction](human_prediction_received.json), [AI-assisted background](NWC_TEST_BACKGROUND.md). Replay checks read the first-run record; they do not replace or redate it.']
    (V/'LOCKED_CHANGED_INPUT_RECORD.md').write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
    return {'status':'COMPLETE; precommit integrity and independent replay PASS','precommit_sha256':digest,
      'precommit_timestamp_utc':record['precommit_timestamp_utc'],'first_execution_utc':result['executed_at_utc'],
      'actual_value_per_share_usd':actual['new_value_per_share_usd'],'inside_human_range':result['actual_inside_human_value_range'],
      'direction_match':result['expected_actual_direction_match'],'decision_effect':actual['decision_effect']}


def main():
    V.mkdir(exist_ok=True);d=model.load()
    result={'executed_at_utc':datetime.now(timezone.utc).isoformat(),
      'independent_source_definition':independent_source(d),
      'known_answer':known_answers(d),'ai_directional_changed_input':directional(d),
      'dcf_boundary_monotonicity_bridge':dcf_and_bridge(d),'peer_policy_definition':peers(d),
      'human_record_status':human_record(d),
      'engine_sha256':sha(ROOT/'model.py'),'inputs_sha256':sha(ROOT/'inputs.json')}
    (V/'validation_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    lines=['# Extended validation evidence',
      'The human AI-off record is validated only after a sealed first execution exists; its original timestamp/hash is preserved. Original weekly-starter answer-key provenance still awaits the published source; the captured ABG answers are labeled accordingly.',
      '## Known answers',model.table(['Year','Metric','Expected','Actual','Result'],result['known_answer']['reconciliation']),
      'ABG arithmetic matches the prior Lab 09 captured answers, including $291.75/share. Original published key not yet independently available. A separate exact FCFF level-perpetuity case gives EV 10 / 10% = 100 USD bn and agrees with the production valuation engine.',
      '## Independent source and definition check',json.dumps(result['independent_source_definition'],indent=2),
      '## AI directional prediction committed before execution',json.dumps(result['ai_directional_changed_input'],indent=2),
      '## DCF boundaries, monotonicity and ownership bridge',model.table(['Test','Result','Evidence'],result['dcf_boundary_monotonicity_bridge']['checks']),
      result['dcf_boundary_monotonicity_bridge']['economic_qualification'],
      'The highest-risk silent failure is omitting the NCI claim while all statements still balance. The deliberate corrupted valuation is rejected by an independent ownership bridge. Full stress scenarios, including funding needs, remain in outputs/results.json.',
      '## Peer policy and multiple definitions',json.dumps(result['peer_policy_definition'],indent=2),
      '## Human locked record',
      json.dumps(result['human_record_status'],indent=2),
      'See [Locked Changed-Input Record](LOCKED_CHANGED_INPUT_RECORD.md) for the human prediction, AI-off confirmation, old/new input and units, precommit timestamp/hash, expected/actual directions, value-range comparison, decision effect and diagnosis. The older September OAT lock remains a retrospective reproducibility check.',
      '## Cold run and AI-output review',
      'See [cold-run log](COLD_RUN.md) when generated, and [AI output review](AI_OUTPUT_REVIEW.md). The full machine-readable checks and 75-point scenario/WACC/g grid are saved in validation_results.json.']
    (V/'VALIDATION.md').write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
    print('PASS: captured ABG reconciliation, exact synthetic FCFF case, independent XBRL definition check, precommitted AI directional test, 75 DCF grid points, boundary/bridge failure tests, peer definitions. Human record: '+result['human_record_status']['status']+'. Original published key provenance remains pending.')


if __name__=='__main__':main()
