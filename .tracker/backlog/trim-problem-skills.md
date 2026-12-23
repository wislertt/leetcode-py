# Trim the skills each batch subagent reads

Status: needs-triage

Every subagent reads `problem-creation/SKILL.md` (about 39,000 characters) and `test-quality-assurance/SKILL.md` (about 12,000) in full. Both carry stories of past failures and rules said more than once; `consistency-fix/SKILL.md` has the same habit.

- Keep each rule that still holds, without its story. Move the branches few problems need (design, interactive, linked list) into files beside the skill.
- Done 2026-12-23: `problem-creation/SKILL.md` is 20,775 bytes, with the special types, premium problems and tags in pages beside it. Batches after this date measure the trimmed skill. Left: `test-quality-assurance/SKILL.md` and `consistency-fix/SKILL.md`.
- Hypothesis: a subagent uses fewer tokens, with no more retries.
- Success: half the characters, and the same share of first-try PASS over one batch of 50 or more.
- Metric: tokens per subagent and first-try PASS share.

## Comments

- 2026-12-23: batch of 10, interrupted and resumed, 8 subagents before the interruption and 4 after. First-try PASS: 10 of 10. Tokens per subagent: about 52,000, over the 4 agents after the resume, with the skills untrimmed (baseline).
