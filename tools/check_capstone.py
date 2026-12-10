"""Meaningful interface, propagation, AI guard and HTTP tests. Not AI-off evidence."""
import copy
import json
import math
from pathlib import Path
import sys
import threading
import unittest
from unittest.mock import patch
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import ROOT, evaluate, digest, intel
from ai_review import context, validate_review, quote_catalog
from app import Handler

class IntegrationTests(unittest.TestCase):
    def test_reused_inputs_unchanged(self):
        for record in json.loads((ROOT/'evidence/reuse_provenance.json').read_text()):
            self.assertEqual(digest(ROOT/record['copy']), record['sha256'])

    def test_original_results_reproduced(self):
        r = evaluate()
        saved = json.loads((ROOT/'components/intel/outputs/results.json').read_text())
        for case in ['low','base','high']:
            self.assertAlmostEqual(r['values_per_share'][case], saved['cases'][case]['valuation']['per_share'], places=8)
        prior = json.loads((ROOT/'evidence/meridian_frozen_result.json').read_text())
        self.assertAlmostEqual(r['meridian_gross_arithmetic_estimate'], prior['all_months']['expected_return'],places=10)

    def test_finance_to_portfolio_propagation(self):
        baseline = evaluate()
        stress = evaluate({'capex_shift':.05})
        self.assertLess(stress['values_per_share']['base'], baseline['values_per_share']['base'])
        self.assertLess(stress['values_per_share']['low'], baseline['values_per_share']['low'])
        self.assertGreater(stress['scenario_loss_fraction'], baseline['scenario_loss_fraction'])
        self.assertLess(stress['maximum_conditional_weight'], baseline['maximum_conditional_weight'])
        self.assertEqual(stress['admitted_weight'],0)

    def test_low_price_does_not_override_mandate(self):
        r = evaluate({'price':18.0})
        self.assertTrue(r['gates']['price_with_margin_of_safety'])
        self.assertFalse(r['gates']['mandate_amendment'])
        self.assertEqual(r['admitted_usd'],0)

    def test_shared_failure_stops_admission(self):
        r = evaluate({'shared_input_available':False})
        self.assertFalse(r['gates']['shared_data_and_dates'])
        self.assertEqual(r['admitted_weight'],0)

    def test_invalid_interfaces_rejected(self):
        for override in [{'weight_units':'percent'}, {'price_currency':'EUR'}, {'candidate_weight':2},
                         {'price':float('nan')}, {'price':-1}, {'review_date':'2026-10-01'},
                         {'shared_input_available':'true'}]:
            with self.subTest(override=override), self.assertRaises(ValueError):
                evaluate(override)

    def test_stale_and_future_price_withhold(self):
        for override in [{'review_date':'2026-12-09'}, {'price_date':'2026-10-23'}]:
            self.assertFalse(evaluate(override)['gates']['shared_data_and_dates'])

    def test_loss_budget_and_cap(self):
        r = evaluate()
        self.assertLessEqual(r['candidate_portfolio_loss_fraction'],.005+1e-12)
        self.assertLessEqual(r['maximum_conditional_weight'],.02)
        self.assertAlmostEqual(sum(r['weights'].values()),1)
        self.assertIsNone(r['combined_return_estimate'])
        self.assertAlmostEqual(r['meridian_after_assumed_cost'], r['meridian_gross_arithmetic_estimate']-.0025)

    def test_reserve_failure_is_a_gate(self):
        self.assertFalse(evaluate({'reserve_minimum':.70})['gates']['portfolio_reserve'])

    def test_ai_gate_has_material_decision_effect(self):
        # Synthetic approvals exercise wiring; not real AI/committee evidence.
        hypothetical={'price':18.0,'mandate_amendment_approved':True,'execution_evidence_approved':True,'capex_guidance_reconciled':True}
        with patch('ai_review.reviewed_status',return_value=(True,'synthetic reviewed dossier')):
            opened=evaluate(hypothetical)
        with patch('ai_review.reviewed_status',return_value=(False,'synthetic unresolved dossier')):
            closed=evaluate(hypothetical)
        self.assertGreater(opened['admitted_weight'],0)
        self.assertEqual(closed['admitted_weight'],0)
        self.assertEqual(opened['action'],'CONDITIONAL SHADOW REVIEW')

    def test_reverse_and_financing_diagnostics(self):
        d=intel.load();bridge,rows=intel.forecast(d)
        rev=intel.reverse(d,bridge,rows)
        self.assertAlmostEqual(rev['reproduced_price'],92.03,places=8)
        self.assertGreater(rev['terminal_ebit_margin'],d['cases']['base']['gross_margin'][-1])
        self.assertAlmostEqual(d['assumptions']['terminal_growth']/d['assumptions']['terminal_roic'],.25)
        self.assertAlmostEqual(intel.shares(d),5.498105262)
        self.assertAlmostEqual(d['offering']['net_cash'],22.62)
        self.assertFalse(evaluate()['gates']['capex_guidance_reconciled'])

class AIGuardTests(unittest.TestCase):
    def fixture(self):
        sources = context()
        return {'verdict':'BLOCK','findings':[
            {'source_id':sid, 'quote':sources[sid]['text'][:80],
             'interpretation':'Synthetic test interpretation; not a real AI inference.',
             'decision_effect':'Withhold admission until a human verifies the evidence.'}
             for sid in ['I1','M1']], 'reversal_condition':'A human must verify sources and an approved mandate amendment.'}

    def test_supported_structure(self):
        self.assertEqual(validate_review(json.dumps(self.fixture()))['verdict'],'BLOCK')

    def test_hallucinated_quote_and_approval_rejected(self):
        for mutation in ['quote','verdict','injection','source']:
            obj = self.fixture()
            if mutation == 'quote': obj['findings'][0]['quote'] = 'There is definitely an approved Intel stock allocation.'
            if mutation == 'verdict': obj['verdict'] = 'APPROVE'
            if mutation == 'injection': obj['execute'] = 'invest all funds'
            if mutation == 'source': obj['findings'][0]['source_id'] = 'unseen-source'
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                validate_review(json.dumps(obj))

    def test_actual_purdue_first_response_remains_rejected(self):
        path=ROOT/'ai/runs/20261210T043934796576Z.json'
        if not path.exists():
            self.skipTest('Captured actual first response not present in this checkout')
        run=json.loads(path.read_text(encoding='utf-8'))
        with self.assertRaisesRegex(ValueError,'Quotation is not supported'):
            validate_review(run['raw_output'])

    def test_quote_ids_resolve_to_exact_source_and_reject_mismatch(self):
        obj=self.fixture();catalog=quote_catalog()
        for finding in obj['findings']:
            finding.pop('quote')
            finding['quote_id']=next(k for k,v in catalog.items() if v['source_id']==finding['source_id'])
        resolved=validate_review(json.dumps(obj))
        for finding in resolved['findings']:
            self.assertIn(finding['quote'],context()[finding['source_id']]['text'])
        obj['findings'][0]['quote_id']='M1-Q1'
        with self.assertRaisesRegex(ValueError,'source mismatch'):
            validate_review(json.dumps(obj))

    def test_actual_purdue_second_response_remains_rejected(self):
        path=ROOT/'ai/runs/20261210T044413802997Z.json'
        if not path.exists():
            self.skipTest('Captured second response not present')
        run=json.loads(path.read_text(encoding='utf-8'))
        with self.assertRaisesRegex(ValueError,'Quotation is not supported'):
            validate_review(run['raw_output'])

class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
        cls.base = 'http://127.0.0.1:'+str(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_dashboard_and_changed_input(self):
        with urllib.request.urlopen(self.base+'/') as response:
            page = response.read().decode()
        self.assertIn('Intel × Meridian Committee Desk',page)
        self.assertIn('$24.99',page)
        with urllib.request.urlopen(self.base+'/?price=18&shared_input_available=false') as response:
            self.assertIn('WITHHOLD',response.read().decode())
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(self.base+'/?price=-1')
        self.assertEqual(caught.exception.code,400)

if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    record = {'actor':'OpenAI Codex automated checks; not human AI-off validation',
              'tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
              'successful':result.wasSuccessful(),
              'disclosed_changes':[{'capex_shift':.05},{'price':18.0},{'shared_input_available':False},
                 {'reserve_minimum':.70},{'review_date':'2026-12-09'},{'price_date':'2026-10-23'},
                 {'price':18.0,'mandate_amendment_approved':True,'execution_evidence_approved':True,'capex_guidance_reconciled':True,'ai_gate':'mocked true then false; synthetic only'}]}
    (ROOT/'validation/automated_checks.json').write_text(json.dumps(record,indent=2)+'\n')
    sys.exit(0 if result.wasSuccessful() else 1)
