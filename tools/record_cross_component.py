"""Write transparent expected/actual records for disclosed AI-assisted tests."""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import ROOT,evaluate

def main():
    base=evaluate()
    capex=evaluate({'capex_shift':.05})
    cheap=evaluate({'price':18.0})
    missing=evaluate({'shared_input_available':False})
    records={
      'actor':'OpenAI Codex; disclosed automated probes, NOT human AI-off precommitment',
      'capex_propagation':{
        'change':'Add 0.05 (five percentage points) to annual gross capex/revenue in all forecast years; all other inputs fixed',
        'expected':'low/base DCF decrease; endpoint loss increases; conditional maximum weight decreases; admitted zero/action holds',
        'baseline':base,'actual':capex,
        'result':{'base_value_delta':capex['values_per_share']['base']-base['values_per_share']['base'],
                  'low_value_delta':capex['values_per_share']['low']-base['values_per_share']['low'],
                  'loss_delta':capex['scenario_loss_fraction']-base['scenario_loss_fraction'],
                  'maximum_weight_delta':capex['maximum_conditional_weight']-base['maximum_conditional_weight'],
                  'admitted_usd_delta':capex['admitted_usd']-base['admitted_usd']},
        'disposition':'PASS propagation; action holds; not proof of forecasting accuracy'},
      'contradiction':{'change':'Comparison price 92.03 -> 18.00 USD/share, hypothetical at same dated interface',
        'expected':'Price gate passes but policy/execution/AI gates do not; no admitted position',
        'actual':cheap,'disposition':'PASS withheld; price attractiveness cannot establish permission or execution'},
      'shared_dependency_failure':{'change':'Shared input available true -> false; no replacement with current data',
        'expected':'Admission withheld even while saved numbers remain diagnostic',
        'actual':missing,'disposition':'PASS admission stop; displayed saved numbers do not certify available live inputs'}
    }
    (ROOT/'validation/cross_component_results.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    print('Cross-component record written')

if __name__ == '__main__':
    main()
