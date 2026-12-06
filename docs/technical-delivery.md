[← Assisted workflow](../README.md)

# Product assessment

Use this workflow to understand a specific robot configuration, prepare the technical portion of a proposal, or resolve a question that changes the client's next step.

![Exact configuration → evidence and gaps → scoped review. Obtain missing inputs and return to review.](assets/technical-handoff.png)

## Start with the available records

Provide the latest client notes and the current technical draft. Add the model documentation, radio IDs, BOM and manufacturing information already cleared for use. Missing records do not prevent call preparation; they limit the conclusions we can draw.

Match the information request to the stage. For the preliminary screen after the NDA, use the existing ownership information, product overview and available radio/model records to support the go/no-go and quote. After engagement, use the agreed detailed intake. Do not turn a preliminary assessment into a second full-BOM request, or ask again for information the account owner already requested.

| Area | Information to establish |
|---|---|
| Product | Exact model/variant, intended use, U.S. timing and changes from earlier versions |
| Radios and controls | Host/module FCC IDs, connectivity, autonomy and motion-control locations |
| Components and costs | BOM version, quantities, currency, cost date, purchased versus internally manufactured parts |
| Origin and battery | Actual manufacturing sites and evidence; cell supplier, pack assembler and pack manufacturing steps |
| Manufacturing and testing | Assembly, programming, calibration and testing performed at each European, Asian or U.S. site |
| Software and data | Firmware ownership, update process, cloud services and deployment differences |

Give each assessed configuration a stable ID linked to the model, hardware revision, firmware version, radio/antenna options and relevant manufacturing process. Unknown revisions remain unknown. Keep the received source files unchanged and link each derived fact to its file/version and location. When two records disagree, preserve both and identify which decision needs reconciliation.

## What the agent prepares

- A concise configuration summary with links to the underlying records.
- An evidence table separating client statements, documents, estimates and missing inputs.
- Calculations using the agreed cost basis, with unresolved classifications shown as scenarios.
- The questions that change scope, sourcing, timing or the regulatory route.

For an architecture or manufacturing change, compare the existing design/process with the proposed options before selecting one. Include a no-redesign baseline for review; an engineering change should solve a defined requirement, not follow automatically from a regulatory concern. Map where perception, planning, motion control, stop/interlock functions, communications and updates run, with unknown functions labelled. Before selecting substitute hardware, establish the interface, software/production rights, workload and environmental requirements.

## Design and test readiness

Maintain a short requirements-to-evidence table in the private client record outside this checkout:

| Requirement / risk | Configuration and source | Proposed change | Verification method and pass criterion | Responsible engineer / reviewer | Evidence / unresolved result |
|---|---|---|---|---|---|

Record who owns design implementation and product safety; do not assume Ashore or a lab has accepted that responsibility. Acceptance limits come from the agreed product requirements, hazard analysis and applicable standards reviewed by the appropriate engineer, lab or specialist. A planned test is not a result, and a successful bench check is not field validation or approval.

Before physical testing, agree the safe setup, qualified test owner and stop conditions. Before a supplier or manufacturing transfer recommendation, record the exact drawing/software revision, production rights, quote assumptions, calibration and end-of-line tests, traceability, and unresolved qualification work. Keep estimated capacity, quoted capacity and demonstrated production capability separate.

For any change to hardware, firmware, antenna, supplier, manufacturing process or security/data flow, identify the affected requirements, cost/origin calculations, prior review and test evidence. Assign the impact review and required retesting before carrying an earlier conclusion forward. Reopen affected decisions; do not silently inherit approval from another revision.

For regulatory questions, use the [FCC assessment skill](../.claude/skills/fcc-assessment/SKILL.md). It refreshes the relevant sources and checks applicability before recommending a route. The [workboard](../supply_chains/templates/engagement_workboard.md) is available for deeper work; use only the relevant sections.

## Regulatory review

Luke organizes the technical facts and proposed analysis. Peter or the relevant specialist reviews the interpretation. Give the reviewer enough context to make a decision:

| Include | Example of the information needed |
|---|---|
| Decision | Which cost treatment or authorization path are we evaluating? |
| Configuration | Exact product, manufacturing steps and proposed changes |
| Evidence | Source document, relevant section, date and client records |
| Open point | Which interpretation or missing fact changes the answer? |
| Consequence | Effect on the calculation, sourcing plan or proposed work |

Record the answer with its scope and assumptions. Component-cost accounting, customs origin and FCC authorization may involve different tests; a conclusion under one does not automatically resolve the others.

## What comes back to the team

A short assessment, the supporting evidence/calculation file, and the next decision. Show which conclusions are reviewed and which remain provisional. If an input is missing, identify the specific request that would resolve it.

**Example request:**

> Assess this configuration using the records provided. Identify the facts that could change the U.S. route, reconcile the component costs we have, and prepare the unresolved questions for regulatory review. Do not infer missing BOM rows or a legal conclusion from the meeting notes.
