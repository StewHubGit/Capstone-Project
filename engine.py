"""Integrate the preserved Intel FCFF engine and Meridian portfolio engine."""
import copy
import hashlib
import importlib.util
import json
import math
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

intel = module('capstone_intel', ROOT / 'components/intel/model.py')
portfolio = module('capstone_portfolio', ROOT / 'components/portfolio.py')

def config():
    return json.loads((ROOT / 'config.json').read_text(encoding='utf-8'))

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def evaluate(overrides=None):
    c = config()
    if overrides:
        if set(overrides) - (set(c) | {'price', 'capex_shift', 'nwc_ratio'}):
            raise ValueError('Unknown input override')
        c.update(overrides)
    for key in ['portfolio_usd', 'candidate_weight', 'satellite_cap', 'issuer_cap',
                'reserve_minimum', 'scenario_loss_budget', 'margin_of_safety', 'annual_cost_bps']:
        if isinstance(c[key], bool) or not math.isfinite(c[key]) or c[key] < 0:
            raise ValueError(f'Invalid {key}')
    for key in ['candidate_weight', 'satellite_cap', 'issuer_cap', 'reserve_minimum',
                'scenario_loss_budget', 'margin_of_safety']:
        if c[key] > 1:
            raise ValueError(f'{key} requires decimal weights between zero and one')
    for key in ['shared_input_available', 'mandate_amendment_approved', 'execution_evidence_approved','capex_guidance_reconciled']:
        if type(c[key]) is not bool:
            raise ValueError(f'{key} must be boolean')
    if c['portfolio_usd'] <= 0 or c['margin_of_safety'] >= 1:
        raise ValueError('Positive capital and margin of safety below one required')
    d = copy.deepcopy(intel.load())
    if 'nwc_ratio' in c:
        if not math.isfinite(c['nwc_ratio']) or not 0 <= c['nwc_ratio'] <= 1:
            raise ValueError('NWC/revenue requires decimal 0..1')
        d['assumptions']['nwc_ratio'] = c['nwc_ratio']
    price = c.get('price', d['metadata']['market_close'])
    capex_shift = c.get('capex_shift', 0.0)
    if not math.isfinite(price) or price <= 0 or not math.isfinite(capex_shift) or not 0 <= capex_shift <= .15:
        raise ValueError('Positive finite price and capex shift 0..0.15 required')
    if c['weight_units'] != 'decimal' or c['price_currency'] != 'USD':
        raise ValueError('Shared interface requires USD and decimal weights')
    review = date.fromisoformat(c['review_date'])
    price_day = date.fromisoformat(c['price_date'])
    age = (review-price_day).days
    # All source snapshots were acquired by Oct 22; earlier decisions would leak data.
    if review < date(2026, 10, 22):
        raise ValueError('Review predates ETF acquisition: look-ahead prohibited')
    process_ok = c['shared_input_available'] and 0 <= age <= c['maximum_price_age_days']
    intel.historical_checks(d)
    values = {}
    for case in ['low', 'base', 'high']:
        bridge, rows = intel.forecast(d, case, capex_shift=capex_shift)
        values[case] = intel.value(d, bridge, rows)['per_share']
    threshold = values['base'] * (1-c['margin_of_safety'])
    # Endpoint scenario loss, not a forecast or one-year VaR. Full loss is a separate bound.
    downside = max(0.0, 1-values['low']/price)
    risk_cap = c['satellite_cap'] if downside == 0 else c['scenario_loss_budget']/downside
    maximum = min(c['satellite_cap'], c['issuer_cap'], .35, risk_cap)
    requested = min(c['candidate_weight'], maximum)
    price_ok = price <= threshold
    gates = {
        'shared_data_and_dates': process_ok,
        'price_with_margin_of_safety': price_ok,
        'mandate_amendment': c['mandate_amendment_approved'],
        'human_approved_execution_evidence': c['execution_evidence_approved'],
        'portfolio_reserve': .65 >= c['reserve_minimum'],
        'capex_guidance_reconciled': c['capex_guidance_reconciled'],
    }
    from ai_review import reviewed_status
    ai_ok, ai_note = reviewed_status()
    gates['independently_reviewed_ai_dossier'] = ai_ok
    admitted = requested if all(gates.values()) else 0.0
    weights = [.65, 0, 0, .35-admitted, admitted]
    stats = portfolio.estimate_from_csv(ROOT/'data/prices.csv')
    base_weights = [.65, 0, 0, .35]
    historical = portfolio.portfolio_expected_return(base_weights, [s['expected_return'] for s in stats['sleeves']])
    return {
        'review_date': c['review_date'], 'prepared_date': '2026-12-09',
        'scope': c['decision_scope'], 'currency': 'USD', 'price': price,
        'price_date': c['price_date'], 'price_age_days': age,
        'valuation_date': d['metadata']['valuation_date'],
        'etf_period_end': stats['price_end'], 'etf_months': stats['months'],
        'values_per_share': values, 'entry_review_threshold': threshold,
        'scenario_loss_fraction': downside, 'scenario_loss_budget': c['scenario_loss_budget'],
        'maximum_conditional_weight': maximum, 'candidate_weight_after_caps': requested,
        'candidate_portfolio_loss_fraction': requested*downside,
        'admitted_weight': admitted, 'admitted_usd': admitted*c['portfolio_usd'],
        'portfolio_usd': c['portfolio_usd'], 'weights': dict(zip(['SGOV','IEF','BND','VT','INTC'], weights)),
        'gates': gates, 'failed_gates': [k for k,v in gates.items() if not v],
        'action': 'CONDITIONAL SHADOW REVIEW' if admitted else 'DEFER INTEL ADDITION; $0 LIVE',
        'committee_ask': 'REVISE SYSTEM; DEFER DECISION USE',
        'meridian_gross_arithmetic_estimate': historical,
        'meridian_after_assumed_cost': historical-c['annual_cost_bps']/10000,
        'planning_hurdle': .065, 'reserve_weight': weights[0],
        'reserve_pass': weights[0] >= c['reserve_minimum'],
        'full_loss_bound': admitted,
        'combined_return_estimate': None,
        'combined_return_reason': 'No INTC return series/covariance; DCF price gaps cannot be added to annual ETF returns.',
        'config': c,
        'ai_review_status': ai_note,
        'refresh_status': 'REBUILD REQUIRED FOR CURRENT USE: capex outlook not reconciled; October values remain historical diagnostics.',
        'frozen_valuation_diagnostics': json.loads((ROOT/'validation/valuation_diagnostics.json').read_text(encoding='utf-8')) if (ROOT/'validation/valuation_diagnostics.json').exists() else None,
        'input_hashes': {'intel_inputs': digest(ROOT/'components/intel/inputs.json'),
                         'etf_prices': digest(ROOT/'data/prices.csv')},
    }

def export(result=None):
    r = evaluate() if result is None else result
    path = ROOT/'results/visible_output.json'
    path.write_text(json.dumps(r, indent=2)+'\n', encoding='utf-8')
    owner_confirmed = (ROOT/'evidence/owner_decision.json').exists()
    ownership = 'Sam has adopted the defer/$0/revise decision; education, not investment advice.' if owner_confirmed else 'The analysis and decision require Sam\'s review; education, not investment advice.'
    lines = ['# Frozen visible output', '', '**AI use:** OpenAI Codex assisted implementation, checks and drafting. '+ownership, '',
             f"Historical review: {r['review_date']}; prepared {r['prepared_date']}. Price date {r['price_date']}; ETF endpoint {r['etf_period_end']}. Not a current trade instruction.", '',
             f"**Action: {r['action']}. Committee ask: {r['committee_ask']}.**", '',
             '| Material output | Value |', '| --- | --- |',
             f"| INTC price | ${r['price']:.2f} |",
             f"| DCF low / base / high | ${r['values_per_share']['low']:.2f} / ${r['values_per_share']['base']:.2f} / ${r['values_per_share']['high']:.2f} |",
             f"| Entry review threshold | ${r['entry_review_threshold']:.2f} |",
             f"| Endpoint downside | {r['scenario_loss_fraction']:.2%} |",
             f"| Conditional maximum INTC weight | about {r['maximum_conditional_weight']:.2%} |",
             f"| Admitted INTC weight / dollars | {r['admitted_weight']:.2%} / ${r['admitted_usd']:,.0f} |",
             f"| SGOV / VT | {r['weights']['SGOV']:.0%} / {r['weights']['VT']:.0%} |",
             f"| Meridian gross / after assumed costs / hurdle | {r['meridian_gross_arithmetic_estimate']:.2%} / {r['meridian_after_assumed_cost']:.2%} / 6.50% |", '',
             'Blocked gates: '+', '.join(r['failed_gates']), '', r['combined_return_reason'], '',
             r['refresh_status'], '',
             'Limits: frozen dated sources; unapproved single-stock mandate; modeled scenario losses, not probabilistic loss limits; missing prospective execution evidence; incomplete human/GitHub/AI/video delivery.']
    (ROOT/'results/RESULTS.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    return path

if __name__ == '__main__':
    print(export())
