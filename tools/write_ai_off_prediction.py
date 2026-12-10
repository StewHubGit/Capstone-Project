"""Neutral offline worksheet: never calculates or suggests a changed result."""
from datetime import datetime, timezone
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    target=ROOT/'validation/locked_prediction.json'
    if target.exists():
        raise SystemExit('A prediction already exists. It will not be overwritten.')
    inputs=json.loads((ROOT/'components/intel/inputs.json').read_text(encoding='utf-8'))
    print('Human AI-off prediction worksheet — no calculation or AI call occurs here.')
    print('Use only after the GitHub publication workflow is ready, and close AI first.')
    print('Choose the assumption and new value yourself. No exact dollar forecast is required.')
    print('Already-disclosed capstone probes include capex_shift=0.05 and price=18.00.')
    print('Prior Intel work also tested NWC/revenue=0.14. Do not call those a fresh discovery.')
    print('\nExisting assumptions you may choose between:')
    print('1. Working capital / annual revenue (nwc_ratio): currently '+str(inputs['assumptions']['nwc_ratio'])+' as a decimal.')
    print('2. Additional annual capex / revenue (capex_shift): currently 0.0 as a decimal, added to the existing path.')
    print('Choose one; do not change both. Decimal 0.01 means one percentage point, not one basis point.')
    choice=input('Your choice, 1 or 2: ').strip()
    if choice not in ['1','2']:
        raise SystemExit('No valid choice; no prediction saved.')
    key='nwc_ratio' if choice=='1' else 'capex_shift'
    old=inputs['assumptions']['nwc_ratio'] if choice=='1' else 0.0
    new=float(input('Your new value, as a decimal: ').strip())
    if not 0<=new<=(1.0 if choice=='1' else .15) or new==old:
        raise SystemExit('New value must be different and within the supported input range; nothing saved.')
    fields={
      'human_author':input('Your name: ').strip(),
      'written_utc':datetime.now(timezone.utc).isoformat(),
      'ai_closed_while_predicting':False,
      'input_name':key,'old_value':old,'new_value':new,
      'units':'decimal fraction of annual revenue; not USD or percentage-point display',
      'expected_finance_direction':input('YOUR expected valuation direction (increase/decrease/unchanged/uncertain), and why: ').strip(),
      'expected_portfolio_direction':input('YOUR expected conditional position-ceiling direction, and why: ').strip(),
      'expected_action':input('YOUR expected action (hold/change/evidence insufficient), and why: ').strip(),
      'reason_and_interface':input('YOUR explanation of how the change travels from corporate model to portfolio control: ').strip(),
      'as_of_state':'Frozen October 22 historical review; INTC price/valuation October 19, 2026; ETF endpoint September 30, acquired October 22. All other inputs held fixed.',
    }
    confirm=input('Was AI closed while YOU chose the change and wrote these predictions? Type YES only if true: ').strip()
    if confirm!='YES' or any(not v for k,v in fields.items() if isinstance(v,str)):
        raise SystemExit('Confirmation or a required answer is missing; nothing saved.')
    fields['ai_closed_while_predicting']=True
    with target.open('x',encoding='utf-8') as file:json.dump(fields,file,indent=2,ensure_ascii=False)
    print('\nSaved:',target)
    print('NO changed-input test has been run. Publish this exact file to GitHub first.')
    print('Keep the prediction unchanged. Only after publication, run the separate first-run tool.')

if __name__=='__main__':main()
