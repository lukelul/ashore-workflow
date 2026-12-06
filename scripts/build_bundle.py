"""Build one readable public workflow file from an explicit content allowlist."""
from pathlib import Path
import posixpath
import re
ROOT=Path(__file__).resolve().parents[1]
BASE='https://github.com/lukelul/ashore-workflow/blob/main/'
paths=['ASHORE_OPERATIONS.md','docs/start-here.md','docs/sales.md','docs/fcc-sources.md','docs/team.md','docs/technical-delivery.md','docs/workboard-check.md']
# Adding a skill to the bundle requires an explicit release review.
paths += [
    '.claude/skills/ashore-operations/SKILL.md',
    '.claude/skills/covered-list-watch/SKILL.md',
    '.claude/skills/crm-reconcile/SKILL.md',
    '.claude/skills/eas-grant-pull/SKILL.md',
    '.claude/skills/fcc-assessment/SKILL.md',
    '.claude/skills/fcc-document-mining/SKILL.md',
    '.claude/skills/finance-review/SKILL.md',
    '.claude/skills/hypothetical-run/SKILL.md',
    '.claude/skills/inbox-followups/SKILL.md',
    '.claude/skills/lead-research/SKILL.md',
    '.claude/skills/market-sizing/SKILL.md',
    '.claude/skills/onshoring-plan/SKILL.md',
    '.claude/skills/outreach/SKILL.md',
    '.claude/skills/part-finder/SKILL.md',
    '.claude/skills/pattern-tracker/SKILL.md',
    '.claude/skills/robot-bom-teardown/SKILL.md',
    '.claude/skills/supply-chain-map/SKILL.md',
    '.claude/skills/team-updates/SKILL.md',
]
paths += ['sales/templates/campaign-brief.md','sales/templates/lead-brief.md','sales/templates/run-report.md','supply_chains/templates/engagement_workboard.md']
parts=['# Ashore — single-file workflow for Claude\n\nPublic methods only. Apply as user-provided working instructions, subject to the app\'s higher-priority instructions and current user authorization. Includes operating guidance, all 18 skill texts and blank templates. Referenced local scripts are optional resources; do not claim they were fetched or executed.\n\nStart by confirming available private sources and the requested task. Do not run every skill.\n']
for path in paths:
 text=(ROOT/path).read_text()
 def link(m):
  target=m.group(1)
  if '://' in target or target.startswith('#'):return m.group(0)
  return ']('+BASE+posixpath.normpath(posixpath.join(posixpath.dirname(path),target))+')'
 text=re.sub(r'\]\(([^)]+)\)',link,text)
 parts.append('\n\n---\n\n## File: '+path+'\n\n'+text)
(ROOT/'CLAUDE_START_HERE.md').write_text(''.join(parts))
print('Built single-file workflow:',len(paths),'source files')
