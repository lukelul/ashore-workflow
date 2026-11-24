---
name: eas-grant-pull
description: Find and verify device grants in the FCC Equipment Authorization System for an exact model or applicant.
---

# Verify equipment authorization records
Use the official FCC EAS search and grant pages, deriving controls from current state. Inspect the exact model, applicant legal name, brand aliases and host versus module relationship.

Run a known-positive query before interpreting an empty result. Applicant-name search may require an exact legal name. A blocked page can return HTTP 200; check page title and content, not status alone. Use a permitted interactive route if needed, and report an incomplete check when access remains unavailable.

Read the actual grant and relevant exhibits for FCC ID, grant date, equipment class, rule parts, frequencies and conditions. Preserve source URLs and retrieval dates. Separate an applicant contact from laboratory, agent-of-record and certification-body contacts; current business responsibility needs its own verification.

Deduplicate IDs and distinguish frequency rows, grants, modules, hosts and marketed products. A module grant does not establish whole-host compliance. Applicant country is not manufacturing origin. Do not infer missing authorization from a failed or narrow search.
