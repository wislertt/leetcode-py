# Move the batch skill's shell blocks into a tested script

Status: needs-triage

`.claude/skills/batch-problem-creation/` holds the manifest, scan, name check, tag insert and web fetch as shell blocks that the orchestrator copies on each run. No test covers them. The old manifest block wrote `none` for every tag, and the old report scan gave `comm` numerically sorted input, which it misreads across digit counts.

- One script in `scripts/problem_creation/` with a subcommand for each block, and tests.
- `insert_tag.py` would take a tag such as `blind-75` without its quotes, and append a name that sorts last.
- Hypothesis: the skill loses about a third of its text, and no batch loses or invents a number.
- Success: one batch of 50 or more with no hand-corrected manifest, name file or tag.
- Metric: hand corrections per batch, from the debrief.
