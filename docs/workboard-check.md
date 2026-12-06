[← Assisted workflow](../README.md)

# Keep work from disappearing between stages

Use this for an engagement with several dependent tasks. Keep the action ledger in operator-approved private storage OUTSIDE this public checkout, beside the existing private workboard. Reference the CRM and source documents; do not copy the sales tracker or sensitive client data into shared templates.

Start from [engagement_actions.json](../supply_chains/templates/engagement_actions.json). Its fictional example is not a client record. Replace the references and dates, define the actual tasks, and record which stages are in scope, deferred or out of scope. Do not turn every future stage into immediate work.

```sh
python3 scripts/workboard_check.py /path/to/approved-private-storage/engagement_actions.json --as-of YYYY-MM-DD
```

The date is the operator's local reporting date. The command reads the ledger and prints a report; it does not send, write to the CRM, schedule reminders, verify source contents or perform the work.

## What the check catches

- A stage silently omitted, or an in-scope stage with no work recorded.
- Missing or merely proposed owners; those tasks do not appear ready to start.
- Missing dependencies, cycles, or a task marked advanced while its prerequisites remain unfinished.
- Waiting work without a reason or review date; due items appear in the attention list.
- A client deadline with no source for the promise.
- “Done” without completion evidence, or required reviewer acceptance for a different version.

An `internal_review` date is a time to recheck progress, not a promised client deadline or a reason to send another nudge. A review date does not automatically create a calendar event.

## At the start and end of work

1. Reconcile the existing thread, account and deliverable; update only changed task records. Put missing-access limits in the source record.
2. Run the checker. Resolve errors before relying on its ready list. Choose useful authorized work; a ready task is not permission to send, sign, file or spend.
3. When waiting, record the needed input and next internal review date. When requesting review, identify the reviewer and exact version. Do not assume a teammate accepted an assignment.
4. Before marking done, inspect the result and attach evidence for its completion test. If a dependency changes later, revisit affected downstream tasks; the checker cannot discover a changed external file by itself.

## Technical review evidence

For every material design or regulatory decision, link the exact product/configuration and document version, controlling sources with retrieval dates, applicability analysis, superseding-source search, unresolved facts/access gaps, and the assigned reviewer's recorded answer. A blocked source refresh remains an explicit hold on that conclusion. A reference string passing this checker does not prove the source exists or supports the claim.

For physical work, use a requirements-to-test record: requirement or risk, configuration, change, measurable acceptance criterion, responsible engineer, test procedure, result evidence and reviewer. Planned tests and simulations remain separate from measured hardware results. Do not mark a design safe or production-ready from this ledger alone.
