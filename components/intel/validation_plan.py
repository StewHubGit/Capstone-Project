"""Precommit the AI directional test without calculating its changed-input result."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def main():
    folder=ROOT/'validation';folder.mkdir(exist_ok=True)
    target=folder/'ai_directional_precommit.json'
    if target.exists():
        print('Existing precommit preserved: '+str(target));return
    record={
      'authorship':'Codex AI; does not satisfy the separate human-authored AI-off requirement',
      'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
      'test':'Raise the strategic-investment valuation haircut only',
      'input':'assumptions.investment_haircut','old_value':0.25,'new_value':0.40,
      'units':'fraction of disclosed strategic equity investment book value; 25% to 40%, +15 percentage points',
      'other_independent_inputs':'fixed at canonical base',
      'expected_directions':{'enterprise_value':'unchanged','annual_fcff':'unchanged','parent_equity_value':'decrease','per_share_value':'decrease'},
      'expected_decision_effect':'Watch/defer remains; a larger haircut cannot establish an initiation case at the same market price',
      'diagnosis_if_failed':'If EV or FCFF changes, a nonoperating asset adjustment leaked into operations. If parent value does not fall, the investment claim may be omitted or signed incorrectly.',
      'execution_status':'NOT EXECUTED when this record was created',
      'inputs_sha256':hashlib.sha256((ROOT/'inputs.json').read_bytes()).hexdigest(),
      'engine_sha256':hashlib.sha256((ROOT/'model.py').read_bytes()).hexdigest()}
    payload=json.dumps(record,indent=2)+'\n'
    with target.open('x',encoding='utf-8',newline='\n') as f:f.write(payload)
    digest=hashlib.sha256(payload.encode('utf-8')).hexdigest()
    target.with_suffix('.sha256').write_text(digest+'\n',encoding='utf-8')
    print(payload)
    print('PRECOMMIT SHA256 '+digest)


if __name__=='__main__':main()
