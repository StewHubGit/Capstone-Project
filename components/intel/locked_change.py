"""Prepare or execute the separate HUMAN-authored, AI-off changed-input record.

Preparing never runs the changed case. Execution requires an explicit human
prediction and AI-off attestation, and seals a timestamped copy BEFORE running.
"""
import argparse
import copy
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import model

ROOT=Path(__file__).resolve().parent


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare():
    folder=ROOT/'validation';folder.mkdir(exist_ok=True)
    path=folder/'human_prediction_pending.json'
    if path.exists():return path
    data={'status':'PENDING HUMAN INPUT; CHANGED CASE NOT RUN',
      'prepared_at_utc':datetime.now(timezone.utc).isoformat(),
      'prediction_author':None,'ai_off_attestation':None,'human_prediction_verbatim':None,
      'test_input':'assumptions.nwc_ratio','old_value':0.12,'new_value':0.14,
      'units':'operating noncash NWC / annual revenue, fraction; 12% to 14%, +2 percentage points',
      'other_independent_inputs':'all canonical independent inputs fixed; linked statements and elapsed H2 bridge recalculate',
      'expected_annual_fcff_direction':None,'expected_per_share_direction':None,
      'expected_decision_effect':None,'human_reason':None,
      'precommit_timestamp_utc':None,'precommit_sha256':None,
      'actual_outputs':None,'failure_diagnosis_or_no_change_reason':None,
      'historical_record_note':'The September 29 OAT lock followed exploratory results and has no human AI-off authorship evidence. It is not used to satisfy this requirement.'}
    with path.open('x',encoding='utf-8') as f:json.dump(data,f,indent=2)
    return path


def execute(path):
    record=json.loads(path.read_text(encoding='utf-8'))
    required=['prediction_author','human_prediction_verbatim','expected_annual_fcff_direction','expected_per_share_direction','expected_decision_effect','human_reason']
    if any(not isinstance(record.get(k),str) or not record[k].strip() for k in required) or record.get('ai_off_attestation') is not True:
        raise ValueError('Human prediction and explicit AI-off attestation are required; changed case remains unrun')
    if record['test_input']!='assumptions.nwc_ratio' or record['old_value']!=0.12 or record['new_value']!=0.14:
        raise ValueError('This locked protocol only accepts the prepared 12% to 14% NWC test')
    for key in ['expected_annual_fcff_direction','expected_per_share_direction']:
        if record[key] not in ('increase','decrease','unchanged'):
            raise ValueError(key+' must be increase, decrease or unchanged, authored by the human')
    d=model.load()
    if d['assumptions']['nwc_ratio']!=record['old_value']:raise ValueError('Canonical old input changed')
    record.update(status='SEALED BEFORE EXECUTION',precommit_timestamp_utc=datetime.now(timezone.utc).isoformat(),
      inputs_sha256=sha(ROOT/'inputs.json'),engine_sha256=sha(ROOT/'model.py'),runner_sha256=sha(Path(__file__)))
    seal=ROOT/'validation'/'human_prediction_sealed.json'
    with seal.open('x',encoding='utf-8') as f:json.dump(record,f,indent=2)
    digest=sha(seal)
    seal.with_suffix('.sha256').write_text(digest+'\n',encoding='utf-8')
    print('Precommit persisted before execution: '+record['precommit_timestamp_utc']+' SHA256 '+digest,flush=True)
    # No changed-input forecast is called before the sealed record exists.
    b,r=model.forecast(d);base=model.value(d,b,r)
    altered=copy.deepcopy(d);altered['assumptions']['nwc_ratio']=record['new_value']
    cb,cr=model.forecast(altered);changed=model.value(altered,cb,cr)
    def direction(delta):return 'unchanged' if abs(delta)<1e-9 else ('increase' if delta>0 else 'decrease')
    annual=[{'year':x['year'],'old_fcff_bn':x['fcff'],'new_fcff_bn':y['fcff'],'change_fcff_bn':y['fcff']-x['fcff'],'direction':direction(y['fcff']-x['fcff'])} for x,y in zip(r,cr)]
    actual_direction=direction(changed['per_share']-base['per_share'])
    annual_match=all(x['direction']==record['expected_annual_fcff_direction'] for x in annual)
    matches=annual_match and actual_direction==record['expected_per_share_direction']
    diagnosis=('Directions match the human precommit. Actual per-share direction reflects both operating cash investment and the elapsed-2026 cash bridge. Watch/defer remains because price exceeds revised value and operating evidence is still required.' if matches else
      'Prediction mismatch: inspect operating NWC levels vs changes, 2026 elapsed cash/debt bridge, capex/financing leakage and sign conventions. A mismatch is recorded as a learning outcome, not rewritten after execution.')
    price_range=record.get('expected_value_per_share_range_usd')
    in_range=price_range[0]<=changed['per_share']<=price_range[1] if price_range else None
    diagnosis+=' Terminal NOPAT, growth and ROIC are fixed, so total terminal reinvestment and terminal FCFF remain unchanged; only the working-capital/capex split changes. The 2026 step-up is split between elapsed cash in the equity bridge and remaining-stub FCFF, not charged twice.'
    if in_range is False:diagnosis+=' The actual per-share result is outside the human numerical range; preserve that miss and inspect discounting and bridge timing.'
    result={'status':'EXECUTED; '+('DIRECTION MATCH' if matches else 'PREDICTION MISMATCH'),
      'executed_at_utc':datetime.now(timezone.utc).isoformat(),'precommit_sha256':digest,
      'precommit_timestamp_utc':record['precommit_timestamp_utc'],'record':record,
      'actual_outputs':{'old_value_per_share_usd':base['per_share'],'new_value_per_share_usd':changed['per_share'],
        'per_share_direction':actual_direction,'annual_fcff':annual,
        'old_terminal_value_bn':base['terminal_value'],'new_terminal_value_bn':changed['terminal_value'],
        'old_terminal_fcff_bn':base['terminal_fcff'],'new_terminal_fcff_bn':changed['terminal_fcff'],
        'h2_extra_nwc_bn':cb['h2']['delta_nwc']-b['h2']['delta_nwc'],
        'equity_value_change_bn':changed['equity_value']-base['equity_value'],
        'per_share_change_usd':changed['per_share']-base['per_share'],
        'per_share_percent_change':changed['per_share']/base['per_share']-1,
        'pv_explicit_fcff_change_bn':changed['pv_explicit']-base['pv_explicit'],
        'pv_remaining_2026_stub_change_bn':changed['pv_stub']-base['pv_stub'],
        'base_valuation_cash_bn':b['valuation_bs_estimate']['cash'],'changed_valuation_cash_bn':cb['valuation_bs_estimate']['cash'],
        'decision_effect':'Watch/defer remains; no initiation at the dated price'},
      'expected_actual_direction_match':matches,'actual_inside_human_value_range':in_range,
      'failure_diagnosis_or_no_change_reason':diagnosis}
    target=ROOT/'validation'/'human_changed_input_result.json'
    with target.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--execute',type=Path,help='Execute only after the named human-authored record is complete')
    args=p.parse_args()
    if args.execute:execute(args.execute)
    else:print('Prepared without execution: '+str(prepare()))


if __name__=='__main__':main()
