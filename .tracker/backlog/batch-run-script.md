# Measure the batch script on a real batch

Status: needs-triage

- Run one batch of 50 or more with `scripts/problem_creation/batch.py`.
- The tag insert and the web fetch are still shell blocks, fed by `batch.py status --list`, and no batch has run them. `insert_tag.py` would take a tag such as `blind-75` without its quotes, and append a name that sorts last.
- Hypothesis: no batch loses or invents a number.
- Success: one batch of 50 or more with no hand-corrected manifest, problem name or tag.
- Metric: hand corrections per batch, from the debrief.

## Comments

- 2026-12-23: batch of 10, interrupted and resumed, 8 subagents before the interruption and 4 after. Hand corrections: 0. Every problem was untagged, so the tag insert did not run. 89.7 problems per hour (resumed, not comparable).
- 2026-12-23: batch of 20, 8 subagents, not interrupted. Hand corrections to the manifest, names or tags: 0, but 2 leftover folders were moved out by hand. The web fetch block ran for 1 premium problem, unchanged. Every problem was untagged, so the tag insert did not run. 251.0 problems per hour.
- 2026-12-23: batch of 35, 8 subagents, not interrupted. Hand corrections to the manifest, names or tags: 0. The web fetch block ran for 11 premium problems, and 5 of them were SQL and were skipped. Every problem was untagged, so the tag insert did not run. 356.4 problems per hour.
- 2026-12-23: batch of 60, 8 subagents, run by two orchestrators with a gap between them. Hand corrections to the manifest, names or tags: 0. The web fetch block ran for 10 premium problems, and none was SQL. Every problem was untagged, so the tag insert did not run. 241.4 problems per hour (resumed, not comparable).
