"""Capture Sam's supplied prediction and subsequent explicit AI-off confirmation.

This writes the received record only; it never imports the model or runs a case.
"""
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def main():
    pending=ROOT/'human_prediction_pending.json'
    record=json.loads(pending.read_text(encoding='utf-8'))
    text=(ROOT/'human_prediction_verbatim.txt').read_text(encoding='utf-8').rstrip('\n')
    record.update(status='HUMAN PREDICTION RECEIVED; AI-OFF CONFIRMED; CHANGED CASE NOT RUN',
      prediction_author='Sam Stewart (user)',ai_off_attestation=True,
      ai_off_confirmation_verbatim='Yes',
      ai_off_confirmation_context='User answered the direct question whether they wrote this prediction themselves with AI off; prior AI-assisted background remains disclosed.',
      human_prediction_verbatim=text,
      human_prediction_text_sha256=hashlib.sha256(text.encode('utf-8')).hexdigest(),
      captured_at_utc=datetime.now(timezone.utc).isoformat(),
      expected_annual_fcff_direction='decrease',expected_per_share_direction='decrease',
      expected_terminal_value_direction='unchanged or negligible change',
      expected_value_per_share_range_usd=[24.5,24.7],
      expected_h2_extra_nwc_bn=1.25,expected_explicit_pv_loss_approx_bn=0.45,
      expected_total_value_loss_approx_bn=1.7,
      expected_decision_effect='No change. Stay at watch/defer.',human_reason=text)
    record['background_disclosure']='At Sam\'s request, AI explained NWC definitions, baseline forecasts, model formulas, elapsed-period bridge and terminal convention before the human prediction. Sam then supplied the prediction and explicitly confirmed it was written by them with AI off. This discloses AI-assisted preparation separately from human prediction authorship.'
    received=ROOT/'human_prediction_received.json'
    payload=(json.dumps(record,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
    with received.open('xb') as f:f.write(payload)
    digest=hashlib.sha256(payload).hexdigest()
    received.with_suffix('.sha256').write_text(digest+'\n',encoding='utf-8')
    pending.write_bytes(payload)
    print('Prediction and confirmation captured before execution: '+record['captured_at_utc'])
    print('Received-record SHA256: '+digest)
    print('Changed case remains unrun by this capture script.')


if __name__=='__main__':main()
