---
name: robot-bom-teardown
description: Build a sourced public robot architecture and BOM cost scenario, compare reusable component specifications, and model sourcing changes. Use for public product research; client ratios and regulatory eligibility require client evidence and scoped review.
---

# Public product architecture and BOM scenarios

Read `ASHORE_OPERATIONS.md`. Use public or independently obtained sources; do not use private client BOMs for cross-client research. Choose the archetype and component question requested, rather than building every robot category.

Identify the major components, quantities, specifications and cost evidence. Then compare technically compatible alternatives against the buyer's actual need. Regulatory cost-share scenarios use `fcc-assessment` to establish the applicable test; they are one possible analysis, not the default purpose of every BOM.

Drones/UAS have a separate regulatory framework. Being excluded from the ground-robot definition does not establish that a drone is unrestricted. Do not carry a historical actuator price multiple or origin assumption into a new cost model.

## Source hierarchy — and the failure mode to avoid

| Rank | Source | Tag |
|---|---|---|
| 1 | Physical teardown / iFixit-style with part numbers | `[P]` |
| 2 | Published teardown or analyst BOM (named, dated) | `[S]` |
| 3 | Supplier quote or distributor price for the identified part | `[S]` |
| 4 | Comparable-part inference | `[U]` |
| 5 | Category-level guess | `[E]` |

**The failure mode: a BOM built from tier-4/5 rows that reads like tier-1.** Every row
carries `source_type` and `confidence`. A cost-share matrix where most rows are `inference`
is a hypothesis, and must be labelled as one when it leaves the repo.

List prices are not BOM costs. Volume pricing is typically far below distributor single-unit
— if you use list, say so and don't quietly treat it as landed cost.

## Schema

Use this schema in approved private work storage:

```
robot_archetype, make_model, component, subsystem, qty, unit_cost_usd,
extended_cost_usd, pct_of_bom, country_of_origin, us_sourceable,
us_price_multiple, source_url, source_type, confidence, retrieved_date
```

Normalise `subsystem` to this fixed list so archetypes can be compared:

`actuation | compute | sensing | power_battery | power_electronics | structure |
connectivity | harness_connectors | other`

## Optional content scenarios

Confirm the applicable test, cost basis and manufacturing/origin treatment before calculating a client ratio. For exploratory research, show explicit conditional scenarios with unknown inputs preserved. Do not carry a generic threshold, COTS treatment or subcomponent rule from an older dossier into a recommendation.

Keep cells, pack assembly, component manufacturing and end-product assembly distinct. Split architectures require facts about autonomy, communication, sales configuration and manufacturing; separation alone is not a compliance conclusion.

### Deliverables

1. A public architecture/BOM with source and confidence per row.
2. A comparison of compatible component alternatives, available cost evidence and integration work.
3. If requested, a sourcing sensitivity model under stated regulatory assumptions, with the questions requiring review.

## Sanity checks before publishing

- Do `extended_cost_usd` sum to a plausible total BOM for that class? A humanoid BOM
  totalling $2k or $200k should stop you.
- Does `pct_of_bom` sum to ~100%?
- Is the actuator share consistent with the count and unit price?
- Are you comparing like with like — landed cost vs list vs volume?
- **State the BOM total and its confidence alongside every percentage.** A share of an
  unknown total is not a number.

## Build versus buy

Verify the current make/buy arrangement per company and product before treating it as a component customer. An old report or an in-house assembly capability does not establish its current purchasing intent.
