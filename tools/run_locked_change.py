"""Run only AFTER Sam's AI-off prediction is published at an immutable GitHub commit.

This tool checks that the exact prediction bytes are present at that commit before
evaluating the changed input. Never rewrites the prediction or first result.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import urllib.request
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import ROOT, evaluate, intel

def baseline_input_value(key, base):
    if key=='price':
        return base['price']
    if key=='nwc_ratio':
        return intel.load()['assumptions']['nwc_ratio']
    if key=='capex_shift':
        return 0.0
    return base['config'].get(key)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--commit-url',required=True,help='https://github.com/OWNER/REPO/commit/40-character-SHA')
    args = p.parse_args()
    match = re.fullmatch(r'https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/commit/([0-9a-f]{40})',args.commit_url)
    if not match:
        p.error('Use a full immutable GitHub commit URL')
    result_path = ROOT/'validation/locked_first_result.json'
    if result_path.exists():
        p.error('First result already exists; it will not be overwritten')
    prediction_path = ROOT/'validation/locked_prediction.json'
    raw = prediction_path.read_bytes()
    pred = json.loads(raw)
    required = ['human_author','written_utc','ai_closed_while_predicting','input_name','old_value',
                'new_value','units','expected_finance_direction','expected_portfolio_direction',
                'expected_action','reason_and_interface','as_of_state']
    if any(k not in pred or pred[k] in ['',None] for k in required) or pred['ai_closed_while_predicting'] is not True:
        p.error('Complete the human-authored AI-off prediction first')
    owner,repo,sha = match.groups()
    url = f'https://raw.githubusercontent.com/{owner}/{repo}/{sha}/validation/locked_prediction.json'
    with urllib.request.urlopen(url,timeout=30) as response:
        published = response.read(1000000)
    if published != raw:
        p.error('Published prediction differs from the local prediction')
    verified_at = datetime.now(timezone.utc).isoformat()
    base = evaluate()
    key = pred['input_name']
    current = baseline_input_value(key,base)
    if current is None or current != pred['old_value'] or pred['new_value'] == current:
        p.error('Old value does not match the frozen baseline, or no change supplied')
    changed = evaluate({key:pred['new_value']})
    record = {'prediction_commit_url':args.commit_url,'published_prediction_url':url,
              'prediction_sha256':hashlib.sha256(raw).hexdigest(),
              'prediction_verified_before_run_utc':verified_at,
              'result_utc':datetime.now(timezone.utc).isoformat(),
              'prediction_verbatim':pred,'baseline':base,'changed':changed,
              'actual_deltas':{'base_value_per_share':changed['values_per_share']['base']-base['values_per_share']['base'],
                'maximum_weight':changed['maximum_conditional_weight']-base['maximum_conditional_weight'],
                'admitted_usd':changed['admitted_usd']-base['admitted_usd']},
              'human_reconciliation':'PENDING: compare direction, diagnose divergence, state action/reversal; keep original prediction'}
    with result_path.open('x',encoding='utf-8') as out:
        json.dump(record,out,indent=2)
    print(result_path)

if __name__ == '__main__':
    main()
