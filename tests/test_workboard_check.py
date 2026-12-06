import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('workboard_check', Path(__file__).resolve().parents[1] / 'scripts/workboard_check.py')
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def example():
    return {'record_ref': 'private account record', 'scope_ref': 'approved internal preparation',
            'stages': {s: {'disposition': 'in_scope' if s == 'technical' else 'deferred',
                           'reason': 'outside current technical preparation'} for s in gate.STAGES},
            'tasks': [{'id': 'T1', 'stage': 'technical', 'title': 'Map control allocation',
                       'source_ref': 'call transcript version 1', 'completion_test': 'Evidence-linked map',
                       'owner': 'Technical operator', 'owner_status': 'confirmed', 'status': 'planned',
                       'next_action': 'Compare current diagram to transcript', 'review_on': '2026-12-07',
                       'date_kind': 'internal_review', 'review_required': True, 'depends_on': []}]}


class WorkboardTests(unittest.TestCase):
    def run_board(self, b):
        return gate.evaluate(b, '2026-12-05')

    def test_ready_case_is_not_permission_or_completion(self):
        r = self.run_board(example())
        self.assertTrue(r['valid'])
        self.assertEqual(r['ready'], ['T1'])
        self.assertIn('no source/access/legal validation', r['limits'])

    def test_missing_stage_cannot_silently_disappear(self):
        b = example(); del b['stages']['continuing']
        self.assertFalse(self.run_board(b)['valid'])

    def test_in_scope_stage_requires_work(self):
        b = example(); b['stages']['scope'] = {'disposition': 'in_scope'}
        self.assertFalse(self.run_board(b)['valid'])

    def test_exclusion_needs_reason(self):
        b = example(); b['stages']['scope']['reason'] = 'TBD'
        self.assertFalse(self.run_board(b)['valid'])

    def test_proposed_owner_does_not_appear_ready(self):
        b = example(); b['tasks'][0]['owner_status'] = 'proposed'
        r = self.run_board(b)
        self.assertTrue(r['valid']); self.assertFalse(r['ready']); self.assertTrue(r['attention'])

    def test_cannot_advance_without_owner(self):
        b = example(); b['tasks'][0].update(status='in_progress', owner='UNKNOWN')
        self.assertFalse(self.run_board(b)['valid'])

    def test_waiting_requires_reason_and_revisit(self):
        b = example(); b['tasks'][0]['status'] = 'waiting'
        self.assertFalse(self.run_board(b)['valid'])
        b['tasks'][0]['waiting_for'] = 'Client diagram'
        self.assertTrue(self.run_board(b)['valid'])
        b['tasks'][0].pop('review_on')
        self.assertFalse(self.run_board(b)['valid'])

    def test_due_date_surfaces_without_inventing_completion(self):
        b = example(); b['tasks'][0]['review_on'] = '2026-12-04'
        self.assertIn('review due 2026-12-04', ' '.join(self.run_board(b)['attention']))

    def test_client_promise_requires_reference(self):
        b = example(); b['tasks'][0]['date_kind'] = 'client_commitment'
        self.assertFalse(self.run_board(b)['valid'])

    def test_blocked_dependency_not_ready_and_cannot_be_done(self):
        b = example(); task = copy.deepcopy(b['tasks'][0]); task.update(id='T2', depends_on=['T1'])
        b['tasks'].append(task)
        self.assertEqual(self.run_board(b)['ready'], ['T1'])
        task['status'] = 'done'
        self.assertFalse(self.run_board(b)['valid'])

    def test_missing_dependency_and_cycles_fail(self):
        for dep in ('missing', 'T1'):
            b = example(); b['tasks'][0]['depends_on'] = [dep]
            self.assertFalse(self.run_board(b)['valid'])

    def test_duplicate_ids_fail(self):
        b = example(); b['tasks'].append(copy.deepcopy(b['tasks'][0]))
        self.assertFalse(self.run_board(b)['valid'])

    def test_done_needs_real_reference_and_matching_review_version(self):
        b = example(); t = b['tasks'][0]
        t.update(status='done', version='v2', completion_evidence=['private map v2'],
                 review={'reviewer': 'Assigned reviewer', 'status': 'accepted',
                         'version': 'v2', 'evidence_ref': 'review record'})
        self.assertTrue(self.run_board(b)['valid'])
        t['review']['version'] = 'v1'
        self.assertFalse(self.run_board(b)['valid'])
        t['review']['version'] = 'v2'; t['completion_evidence'] = ['UNKNOWN']
        self.assertFalse(self.run_board(b)['valid'])

    def test_missing_review_requirement_is_not_false(self):
        b = example(); del b['tasks'][0]['review_required']
        self.assertFalse(self.run_board(b)['valid'])

    def test_malformed_records_fail_without_crashing(self):
        for b in ([], {}, {'stages': []}, {'stages': {'technical': None}, 'tasks': example()['tasks']},
                  {'tasks': [None]}, {'tasks': 'bad'}):
            self.assertFalse(self.run_board(b)['valid'])

    def test_not_applicable_dependency_does_not_satisfy_required_work(self):
        b = example(); t = copy.deepcopy(b['tasks'][0]); t.update(id='T2', depends_on=['T1'])
        b['tasks'][0].update(status='not_applicable', reason='Excluded after review')
        b['tasks'].append(t)
        self.assertFalse(self.run_board(b)['ready'])


if __name__ == '__main__':
    unittest.main()
