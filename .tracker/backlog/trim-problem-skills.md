# Trim the skills each batch subagent reads

Status: needs-triage

Every subagent reads `problem-creation/SKILL.md` (about 39,000 characters) and `test-quality-assurance/SKILL.md` (about 12,000) in full. Both carry stories of past failures and rules said more than once; `consistency-fix/SKILL.md` has the same habit.

- Keep each rule that still holds, without its story. Move the branches few problems need (design, interactive, linked list) into files beside the skill.
- Hypothesis: a subagent uses fewer tokens, with no more retries.
- Success: half the characters, and the same share of first-try PASS over one batch of 50 or more.
- Metric: tokens per subagent and first-try PASS share.
