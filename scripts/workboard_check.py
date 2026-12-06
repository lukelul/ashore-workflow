#!/usr/bin/env python3
"""Audit a private action ledger. Read-only; validates records, not their truth."""
import argparse
from datetime import date
import json
from pathlib import Path

STAGES = ('discovery', 'scope', 'onboarding', 'technical', 'plan',
          'implementation', 'continuing', 'manufacturing')
STATES = {'planned', 'in_progress', 'waiting', 'review', 'done', 'not_applicable'}
EMPTY = {'', 'unknown', 'tbd', 'none', 'n/a', '?', 'pending'}


def present(value):
    return isinstance(value, str) and value.strip().lower() not in EMPTY


def evaluate(board, as_of):
    today = date.fromisoformat(as_of)
    errors, attention, ready = [], [], []
    if not isinstance(board, dict):
        return {'valid': False, 'errors': ['workboard must be an object'],
                'attention': [], 'ready': [], 'as_of': as_of}
    for field in ('record_ref', 'scope_ref'):
        if not present(board.get(field)):
            errors.append(f'missing {field}')
    stages = board.get('stages', {})
    if not isinstance(stages, dict):
        stages = {}
        errors.append('stages must be an object')
    for stage in STAGES:
        entry = stages.get(stage, {})
        if not isinstance(entry, dict):
            entry = {}
        disposition = entry.get('disposition')
        if disposition not in {'in_scope', 'deferred', 'out_of_scope'}:
            errors.append(f'{stage}: missing/invalid disposition')
        if disposition != 'in_scope' and not present(entry.get('reason')):
            errors.append(f'{stage}: deferred/excluded stage needs a reason')
    unknown_stages = set(stages) - set(STAGES)
    if unknown_stages:
        errors.append('unknown stages: ' + ', '.join(sorted(unknown_stages)))
    tasks = board.get('tasks', [])
    if not isinstance(tasks, list):
        tasks = []
        errors.append('tasks must be a list')
    by_id = {}
    for task in tasks:
        if not isinstance(task, dict) or not present(task.get('id')):
            errors.append('task missing valid id')
            continue
        key = task['id']
        if key in by_id:
            errors.append(f'{key}: duplicate id')
        by_id[key] = task
    for stage in STAGES:
        entry = stages.get(stage, {})
        if isinstance(entry, dict) and entry.get('disposition') == 'in_scope':
            if not any(t.get('stage') == stage and t.get('status') != 'not_applicable'
                       for t in by_id.values()):
                errors.append(f'{stage}: in-scope stage has no actionable task')
    graph = {}
    for key, task in by_id.items():
        for field in ('title', 'source_ref', 'completion_test'):
            if not present(task.get(field)):
                errors.append(f'{key}: missing {field}')
        stage, state = task.get('stage'), task.get('status')
        if stage not in STAGES:
            errors.append(f'{key}: unknown stage')
        elif state != 'not_applicable' and (not isinstance(stages.get(stage), dict)
                or stages[stage].get('disposition') != 'in_scope'):
            errors.append(f'{key}: active task belongs to deferred/excluded stage')
        if state not in STATES:
            errors.append(f'{key}: invalid status')
        deps = task.get('depends_on', [])
        if not isinstance(deps, list) or any(not isinstance(d, str) for d in deps):
            errors.append(f'{key}: depends_on must be a list of task ids')
            deps = []
        graph[key] = deps
        for dep in deps:
            if dep not in by_id:
                errors.append(f'{key}: missing dependency {dep}')
        blocked = [d for d in deps if by_id.get(d, {}).get('status') != 'done']
        if blocked and state in {'done', 'in_progress', 'review'}:
            errors.append(f'{key}: advanced before dependencies completed: {blocked}')
        if state == 'not_applicable':
            if not present(task.get('reason')):
                errors.append(f'{key}: exclusion needs reason')
            continue
        owner_ok = present(task.get('owner')) and task.get('owner_status') == 'confirmed'
        if not owner_ok:
            attention.append(f'{key}: owner unassigned or not confirmed')
            if state in {'in_progress', 'review', 'done'}:
                errors.append(f'{key}: work advanced without confirmed owner')
        if state != 'done':
            if not present(task.get('next_action')):
                errors.append(f'{key}: missing next_action')
            if task.get('date_kind') not in {'internal_review', 'client_commitment'}:
                errors.append(f'{key}: date_kind must distinguish internal review from client promise')
            try:
                review_on = date.fromisoformat(task.get('review_on', ''))
                if review_on <= today:
                    attention.append(f'{key}: review due {review_on}')
            except (ValueError, TypeError):
                errors.append(f'{key}: missing/invalid review_on')
            if task.get('date_kind') == 'client_commitment' and not present(task.get('date_evidence')):
                errors.append(f'{key}: client deadline needs evidence')
        if state == 'waiting' and not present(task.get('waiting_for')):
            errors.append(f'{key}: waiting state needs waiting_for')
        review_required = task.get('review_required')
        if not isinstance(review_required, bool):
            errors.append(f'{key}: explicitly set review_required true or false')
        if state in {'review', 'done'} and review_required is True:
            review = task.get('review', {})
            if not isinstance(review, dict):
                review = {}
            if not present(review.get('reviewer')):
                errors.append(f'{key}: missing required reviewer')
            if not present(task.get('version')):
                errors.append(f'{key}: reviewed deliverable needs version')
            if state == 'done' and (review.get('status') != 'accepted'
                    or not present(review.get('evidence_ref'))
                    or review.get('version') != task.get('version')):
                errors.append(f'{key}: acceptance missing or does not match current version')
        if state == 'done':
            evidence = task.get('completion_evidence')
            if not isinstance(evidence, list) or not evidence or not all(present(x) for x in evidence):
                errors.append(f'{key}: done needs completion evidence')
        elif state == 'planned' and owner_ok and not blocked:
            ready.append(key)
        if blocked and state in {'planned', 'waiting'}:
            attention.append(f'{key}: waiting on dependencies {blocked}')
    visited, visiting = set(), set()
    def visit(key):
        if key in visiting:
            errors.append(f'{key}: dependency cycle')
            return
        if key in visited:
            return
        visiting.add(key)
        for dep in graph.get(key, []):
            if dep in graph:
                visit(dep)
        visiting.remove(key)
        visited.add(key)
    for key in graph:
        visit(key)
    return {'as_of': as_of, 'valid': not errors, 'errors': errors,
            'attention': attention, 'ready': ready if not errors else [],
            'limits': 'Declared records only; no source/access/legal validation, authority to act, or background execution.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--as-of', required=True, help='Operator-local YYYY-MM-DD')
    args = parser.parse_args()
    try:
        result = evaluate(json.loads(args.file.read_text()), args.as_of)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result['valid'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
