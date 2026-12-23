# Measure the batch script on a real batch

Status: needs-triage

`.agents/skills/batch-problem-creation/` held the manifest, scan, attempt log and name check as shell blocks that the orchestrator copied on each run, with no test.

Done: `scripts/problem_creation/batch.py` keeps the batch's state, with tests in `tests/repo/test_batch.py`, and the skill calls it. Workers log each attempt by its token and write no name files.

Left:

- Run one batch of 50 or more with it. The new skill text has not run a batch yet.
- The tag insert and the web fetch are still shell blocks, fed by `batch.py status --list`. `insert_tag.py` would take a tag such as `blind-75` without its quotes, and append a name that sorts last.
- Hypothesis: the skill loses about a third of its text, and no batch loses or invents a number.
- Success: one batch of 50 or more with no hand-corrected manifest, problem name or tag.
- Metric: hand corrections per batch, from the debrief.
