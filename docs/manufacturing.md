[← Assisted workflow](../README.md)

# Supply chain and manufacturing

Use this workflow to investigate a specific part, compare suppliers, or work out whether a U.S. manufacturing route is technically and economically plausible.

![Buyer need → matching specifications → quoted costs → funded pilot → production proof. Revisit assumptions when tests fail.](assets/manufacturing-steps.png)

## Start with the part and buyer need

Provide the required specification, intended use, volume, timing and available cost evidence. For a public research task, use public or independently obtained information. Client BOMs and supplier records remain within their permitted purpose.

## What the agent does

| Work | Result |
|---|---|
| Define the part | Comparable torque/speed, voltage, interface, duty cycle, environment and test requirements |
| Research suppliers | Current products, manufacturing locations, source quality and gaps in capability evidence |
| Compare costs | Available quotes and estimates, including freight/duty, tooling, labor, yield, warranty and working capital |
| Map production | Process steps, equipment, partner responsibilities and inputs needed to verify capacity |
| Plan a test | Sample scope, acceptance criteria, cost, funding and decisions before production |

Use [part-finder](../.claude/skills/part-finder/SKILL.md) for a supplier/part study and [onshoring-plan](../.claude/skills/onshoring-plan/SKILL.md) for a costed process proposal. Preserve unknown prices and origin classifications. A supplier's headquarters is not evidence of the part's manufacturing location.

## What the team reviews

Luke reviews technical fit and the process assumptions. The commercial owner reviews buyer commitment, terms and funding. Finance reviews the cost model when assigned. Peter or the relevant specialist reviews regulatory/origin assumptions that affect the proposal.

If an input is missing, calculate what it would need to be. For example: at the buyer's target price, what is the maximum allowable unit cost? The next step is then a specific quote or measurement.

## When several clients appear to need the same part

Use [pattern-tracker](../.claude/skills/pattern-tracker/SKILL.md) only with public, independent or explicitly permitted observations. Compare compatible specifications and distinct buyers. The agreed research criteria help prioritize feasibility work; they do not approve investment. Reliability, availability and integration opportunities can be evaluated on their own commercial evidence.

## Output

A supplier/route comparison, a transparent cost model and a proposed next test. Production claims require repeatable test results and a capable process. Equipment purchases remain a separate decision.

> Research this part against the specification and buyer need provided. Compare viable suppliers and manufacturing routes, show the cost evidence and missing inputs, and recommend the smallest useful validation step. Keep public research separate from client material.
