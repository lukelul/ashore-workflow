#!/usr/bin/env python3
"""Offline sales checks and CRM patch planning. Never sends or writes to a service."""
import argparse
import hashlib
import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


def instant(value):
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if result.tzinfo is None:
        raise ValueError('Timestamps must include a UTC offset')
    return result


def fresh(record, now, hours):
    try:
        return bool(record.get('source')) and timedelta(0) <= now - instant(record['checked_at']) <= timedelta(hours=hours)
    except (KeyError, TypeError, ValueError):
        return False


def evaluate(packet, now):
    """A pass means supplied evidence is consistent, not factual verification or authority."""
    lead, policy = packet['lead'], packet['policy']
    missing, blocked = [], []
    evidence = lead.get('evidence', {})
    required = ('product', 'us_trigger', 'responsibility', 'direct_route')
    for name in required:
        if not evidence.get(name, {}).get('summary') or not fresh(evidence[name], now, policy['research_max_age_hours']):
            missing.append(name)
    if not lead.get('account_id') or not lead.get('person_id'):
        missing.append('stable CRM identity')
    if not lead.get('aliases') or not lead.get('domains'):
        missing.append('company aliases and domains')
    if lead.get('identity_resolved') is not True:
        missing.append('alias/parent identity resolution')
    if not lead.get('recipient'):
        missing.append('recipient')
    if evidence.get('direct_route', {}).get('recipient') != lead.get('recipient'):
        missing.append('route evidence for this recipient')
    if not lead.get('owner'):
        missing.append('account owner')
    elif lead['owner'] != policy['operator']:
        blocked.append('teammate-owned account: hand off to its owner')
    if lead.get('status') in ('opted_out', 'declined', 'no_need', 'bounced'):
        blocked.append('suppressed account/contact: ' + lead['status'])
    if lead.get('status') not in ('new', 'active', 'waiting', 'opted_out', 'declined', 'no_need', 'bounced'):
        missing.append('known account status')
    if lead.get('channel') not in policy.get('channels', []):
        blocked.append('channel outside campaign scope')
    if not policy.get('required_history'):
        missing.append('required history sources')
    for channel in policy.get('required_history', []):
        check = lead.get('history', {}).get(channel, {})
        ok = check.get('state') == 'reviewed' and fresh(check, now, policy['history_max_age_hours'])
        if not ok:
            exception = policy.get('history_exceptions', {}).get(channel, {})
            try:
                ok = bool(exception.get('instruction_source')) and exception.get('account_id') == lead.get('account_id') and now <= instant(exception['expires_at'])
            except (KeyError, ValueError):
                ok = False
        if not ok:
            missing.append('history: ' + channel)
    intent = lead.get('intent')
    if intent not in ('first_touch', 'follow_up', 'reply'):
        blocked.append('unsupported intent; routing/adds are separate unqualified actions')
    if intent == 'first_touch' and lead.get('prior_contact') is not False:
        blocked.append('prior contact or unknown history; use existing conversation')
    if intent in ('follow_up', 'reply'):
        if lead.get('prior_contact') is not True or not lead.get('thread_source'):
            missing.append('existing thread')
        if intent == 'reply' and not lead.get('unanswered_inbound_id'):
            missing.append('unanswered incoming message')
        if intent == 'follow_up':
            try:
                if now < instant(lead['next_action_at']):
                    blocked.append('follow-up is not due')
            except (KeyError, ValueError):
                missing.append('explicit follow-up date')
    state = lead.get('send_state', 'unknown')
    if state not in ('not_attempted', 'draft'):
        blocked.append('reconcile existing send/attempt before sending: ' + state)
    if not policy.get('active'):
        blocked.append('campaign paused or inactive')
    authorization = policy.get('authorization', {})
    try:
        authorized = bool(authorization.get('instruction_source')) and lead.get('account_id') in authorization.get('account_ids', []) and lead.get('channel') in authorization.get('channels', []) and intent in authorization.get('intents', []) and instant(authorization['starts_at']) <= now <= instant(authorization['expires_at'])
    except (KeyError, ValueError):
        authorized = False
    if not authorized:
        blocked.append('no current scoped sending authorization')
    sender = packet.get('sender', {})
    if not policy.get('sender') or sender.get('address') != policy.get('sender') or not fresh(sender, now, policy['history_max_age_hours']):
        blocked.append('authenticated sender not verified')
    if not packet.get('draft', {}).get('reviewed') or not packet.get('draft', {}).get('body'):
        missing.append('reviewed tailored message')
    if lead.get('last_outbound_at'):
        try:
            if instant(lead['last_outbound_at']).astimezone(ZoneInfo(policy['reporting_timezone'])).date() == now.astimezone(ZoneInfo(policy['reporting_timezone'])).date() and intent != 'reply':
                blocked.append('same-day unanswered nudge')
        except (ValueError, KeyError):
            missing.append('valid last outbound time')
    qualification = not any(x in missing for x in required + ('alias/parent identity resolution', 'stable CRM identity', 'recipient', 'route evidence for this recipient', 'account owner', 'company aliases and domains', 'required history sources', 'known account status')) and not any(x.startswith('history:') for x in missing) and not any(x.startswith(('suppressed', 'teammate-owned')) for x in blocked)
    # Ranking is only a triage aid. Interest requires a cited actual response.
    score = 3 * bool(evidence.get('us_trigger', {}).get('summary')) + 2 * bool(evidence.get('responsibility', {}).get('summary')) + 2 * bool(evidence.get('direct_route', {}).get('summary')) + 3 * bool(lead.get('interest_source'))
    key = hashlib.sha256(json.dumps([policy.get('campaign_id'), lead.get('account_id'), lead.get('recipient'), intent, lead.get('unanswered_inbound_id'), packet.get('draft', {}).get('body')], ensure_ascii=False).encode()).hexdigest()[:24]
    return {'ready_for_send_check': not missing and not blocked, 'qualification_complete': qualification,
            'priority_score': score, 'interest': 'reported with evidence' if lead.get('interest_source') else 'not established',
            'missing': missing, 'blocked': blocked, 'attempt_key': key,
            'next_step': (missing + blocked + ['Re-read live sent state, then send once within authorization'])[0],
            'notice': 'Offline evidence check only. Reconcile live state immediately before any send.'}


def metrics(events, day, timezone, operator):
    """Count only evidenced events; separate routing and invitations from qualified work."""
    seen, companies, counts = set(), set(), dict(first_touches=0, substantive_replies=0, completed_qualifications=0, routing_messages=0, friend_requests=0)
    quals = set()
    bounced = {e.get('reverses_evidence_id') for e in events if e.get('type') == 'bounce'}
    for e in events:
        if e.get('operator') != operator:
            continue
        if not e.get('evidence_id') or not e.get('account_id') or not e.get('source') or e.get('verified') is not True:
            continue
        if e['evidence_id'] in seen or e['evidence_id'] in bounced:
            continue
        # Idempotency and timestamps apply to all event types.
        seen.add(e['evidence_id'])
        if instant(e['at']).astimezone(ZoneInfo(timezone)).date().isoformat() != day:
            continue
        kind = e.get('type')
        if kind == 'first_touch' and e.get('qualified') is True and e.get('send_state') == 'sent' and e['account_id'] not in companies:
            companies.add(e['account_id']); counts['first_touches'] += 1
        elif kind == 'substantive_reply' and e.get('send_state') == 'sent':
            counts['substantive_replies'] += 1
        elif kind == 'qualification' and e.get('qualified') is True and e['account_id'] not in quals:
            quals.add(e['account_id']); counts['completed_qualifications'] += 1
        elif kind == 'routing' and e.get('send_state') == 'sent':
            counts['routing_messages'] += 1
        elif kind == 'friend_request' and e.get('send_state') == 'sent':
            counts['friend_requests'] += 1
    counts['counted_actions'] = sum(counts[k] for k in ('first_touches', 'substantive_replies', 'completed_qualifications'))
    return counts


def crm_plan(headers, rows, key_column, key, changes, protected=()):
    """Plan existing-row changes by stable ID. Values must include FORMULA strings."""
    if len(headers) != len(set(headers)) or key_column not in headers:
        raise ValueError('Ambiguous or missing headers')
    if key_column in changes or set(changes) & set(protected):
        raise ValueError('Cannot change identity or protected columns')
    if not changes or set(changes) - set(headers):
        raise ValueError('Empty changes or unknown column')
    matches = [r for r in rows if r['values'].get(key_column) == key]
    if len(matches) != 1:
        raise ValueError('Expected one live row with this stable ID')
    row = matches[0]
    patches = []
    for field, after in changes.items():
        before = row['values'].get(field, '')
        if isinstance(before, str) and before.startswith('='):
            raise ValueError('Cannot overwrite formula: ' + field)
        if isinstance(after, str) and after.startswith('='):
            raise ValueError('Use RAW writes; formula changes need a separate review')
        if before != after:
            patches.append({'column': headers.index(field) + 1, 'field': field, 'before': before, 'after': after})
    return {'row': row['row'], 'key_column': key_column, 'key': key, 'headers': headers, 'patches': patches}


def verify_patch(plan, headers, row, after=False):
    if headers != plan['headers'] or row['row'] != plan['row'] or row['values'].get(plan['key_column']) != plan['key']:
        return False
    return all(row['values'].get(p['field'], '') == p['after' if after else 'before'] for p in plan['patches'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['evaluate', 'metrics', 'crm-plan', 'crm-verify'])
    parser.add_argument('input', help='JSON file in approved private storage; fictional example is included')
    parser.add_argument('--now', help='ISO timestamp with offset; required for evaluate')
    args = parser.parse_args()
    with open(args.input) as f:
        data = json.load(f)
    try:
        if args.command == 'evaluate':
            result = evaluate(data, instant(args.now))
        elif args.command == 'metrics':
            result = metrics(data['events'], data['day'], data['timezone'], data['operator'])
        elif args.command == 'crm-plan':
            result = crm_plan(**data)
        else:
            result = {'verified': verify_patch(**data)}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (KeyError, ValueError, TypeError, AttributeError) as exc:
        parser.exit(2, 'Invalid evidence packet: ' + str(exc) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
