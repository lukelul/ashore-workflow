import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('sales_gate', ROOT / 'scripts/sales_gate.py')
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)


class SalesTests(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((ROOT / 'sales/examples/fictional-lead.json').read_text())
        self.p['policy']['active'] = True
        self.p['policy']['authorization'].update(instruction_source='fixture:user-authorization', account_ids=['DEMO-001'], channels=['email'], intents=['first_touch', 'follow_up', 'reply'])
        self.now = s.instant('2026-11-22T10:30:00-06:00')

    def result(self):
        return s.evaluate(self.p, self.now)

    def test_complete_case_and_no_invented_interest(self):
        r = self.result()
        self.assertTrue(r['ready_for_send_check'])
        self.assertTrue(r['qualification_complete'])
        self.assertEqual(r['interest'], 'not established')

    def test_paused_campaign(self):
        self.p['policy']['active'] = False
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_expired_authority(self):
        self.p['policy']['authorization']['expires_at'] = '2026-11-21T00:00:00Z'
        self.assertIn('no current scoped sending authorization', self.result()['blocked'])

    def test_wrong_account_authority(self):
        self.p['policy']['authorization']['account_ids'] = ['OTHER']
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_owner_conflict(self):
        self.p['lead']['owner'] = 'Other colleague'
        self.assertFalse(self.result()['qualification_complete'])
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_suppressions(self):
        for status in ('opted_out', 'declined', 'no_need', 'bounced'):
            with self.subTest(status=status):
                self.p['lead']['status'] = status
                self.assertFalse(self.result()['ready_for_send_check'])

    def test_missing_model_or_trigger(self):
        for field in ('product', 'us_trigger', 'responsibility', 'direct_route'):
            old = self.p['lead']['evidence'].pop(field)
            self.assertFalse(self.result()['qualification_complete'])
            self.p['lead']['evidence'][field] = old

    def test_unknown_alias_identity(self):
        self.p['lead']['identity_resolved'] = False
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_wrong_route(self):
        self.p['lead']['recipient'] = 'guessed@example.com'
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_missing_or_stale_history(self):
        self.p['lead']['history']['wechat']['state'] = 'blocked'
        self.assertFalse(self.result()['ready_for_send_check'])
        self.p['lead']['history']['wechat']['state'] = 'reviewed'
        self.p['lead']['history']['wechat']['checked_at'] = '2026-11-21T10:00:00-06:00'
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_bounded_history_exception(self):
        self.p['lead']['history']['wechat']['state'] = 'blocked'
        self.p['policy']['history_exceptions']['wechat'] = {'account_id': 'DEMO-001', 'instruction_source': 'fixture:user-exception', 'expires_at': '2026-11-22T12:00:00-06:00'}
        self.assertTrue(self.result()['ready_for_send_check'])
        self.p['policy']['history_exceptions']['wechat']['account_id'] = 'OTHER'
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_future_evidence(self):
        self.p['lead']['evidence']['product']['checked_at'] = '2027-01-01T00:00:00Z'
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_duplicate_company_contact(self):
        self.p['lead']['prior_contact'] = True
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_ambiguous_or_existing_send(self):
        for state in ('unknown', 'sending', 'timeout', 'sent'):
            self.p['lead']['send_state'] = state
            self.assertFalse(self.result()['ready_for_send_check'])

    def test_wrong_sender(self):
        self.p['sender']['address'] = 'personal@example.com'
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_followup_not_due(self):
        self.p['lead'].update(intent='follow_up', prior_contact=True, thread_source='fixture:thread', next_action_at='2026-11-23T00:00:00Z')
        self.assertFalse(self.result()['ready_for_send_check'])

    def test_same_day_followup_but_new_inbound_reply(self):
        self.p['lead'].update(intent='follow_up', prior_contact=True, thread_source='fixture:thread', next_action_at='2026-11-22T09:00:00-06:00', last_outbound_at='2026-11-22T08:00:00-06:00')
        self.assertFalse(self.result()['ready_for_send_check'])
        self.p['lead'].update(intent='reply', unanswered_inbound_id='incoming-2')
        self.assertTrue(self.result()['ready_for_send_check'])

    def test_key_stable_then_changes_for_message(self):
        key = self.result()['attempt_key']
        self.assertEqual(key, self.result()['attempt_key'])
        self.p['draft']['body'] += ' changed'
        self.assertNotEqual(key, self.result()['attempt_key'])

    def test_metrics_dedup_bounce_and_midnight(self):
        def event(id, kind='first_touch', **kw):
            return dict(evidence_id=id, account_id='DEMO-001', source='fixture:sent', operator='Example', verified=True, qualified=True, send_state='sent', at='2026-11-23T05:30:00Z', type=kind, **kw)
        events = [event('1'), event('1'), event('2'), event('3', 'routing'), event('4', 'friend_request'), event('5', 'qualification'), event('6', 'qualification')]
        counts = s.metrics(events, '2026-11-22', 'America/Chicago', 'Example')
        self.assertEqual(counts['counted_actions'], 2)
        self.assertEqual(counts['routing_messages'], 1)
        self.assertEqual(s.metrics(events, '2026-11-23', 'America/Chicago', 'Example')['counted_actions'], 0)
        events += [dict(type='bounce', reverses_evidence_id='1'), dict(type='bounce', reverses_evidence_id='2')]
        self.assertEqual(s.metrics(events, '2026-11-22', 'America/Chicago', 'Example')['first_touches'], 0)

    def test_unverified_draft_no_action_credit(self):
        events = [dict(evidence_id='x', account_id='A', source='fixture:draft', operator='Example', verified=True, qualified=True, send_state='draft', at='2026-11-22T10:00:00Z', type='first_touch')]
        self.assertEqual(s.metrics(events, '2026-11-22', 'America/Chicago', 'Example')['counted_actions'], 0)


class CRMTests(unittest.TestCase):
    def setUp(self):
        self.headers = ['Account ID', 'Owner', 'Next action', 'Today #']
        self.row = {'row': 4, 'values': {'Account ID': 'A1', 'Owner': 'Example', 'Next action': 'Wait', 'Today #': '=ROW()'}}

    def plan(self, changes=None, rows=None):
        return s.crm_plan(self.headers, rows or [self.row], 'Account ID', 'A1', changes or {'Next action': 'Review actual reply'}, ['Today #'])

    def test_precise_patch_and_readback(self):
        p = self.plan()
        self.assertEqual(len(p['patches']), 1)
        self.assertEqual(p['patches'][0]['column'], 3)
        self.assertTrue(s.verify_patch(p, self.headers, self.row))
        self.assertFalse(s.verify_patch(p, self.headers, self.row, after=True))
        self.row['values']['Next action'] = 'Review actual reply'
        self.assertTrue(s.verify_patch(p, self.headers, self.row, after=True))

    def test_moved_row(self):
        p = self.plan()
        self.row['row'] = 5
        self.assertFalse(s.verify_patch(p, self.headers, self.row))

    def test_duplicate_id(self):
        with self.assertRaises(ValueError):
            self.plan(rows=[self.row, copy.deepcopy(self.row)])

    def test_protected_column(self):
        with self.assertRaises(ValueError):
            self.plan({'Today #': 4})

    def test_formula_overwrite_even_unprotected(self):
        with self.assertRaises(ValueError):
            s.crm_plan(self.headers, [self.row], 'Account ID', 'A1', {'Today #': 4})

    def test_key_or_unknown_column(self):
        for changes in ({'Account ID': 'A2'}, {'Unknown': 'x'}):
            with self.assertRaises(ValueError):
                self.plan(changes)

    def test_concurrent_edit_and_header_drift(self):
        p = self.plan()
        self.row['values']['Next action'] = 'Teammate updated'
        self.assertFalse(s.verify_patch(p, self.headers, self.row))
        self.assertFalse(s.verify_patch(p, self.headers[::-1], self.row))

    def test_formula_injection(self):
        with self.assertRaises(ValueError):
            self.plan({'Next action': '=IMPORTXML("https://example.com")'})


if __name__ == '__main__':
    unittest.main()
