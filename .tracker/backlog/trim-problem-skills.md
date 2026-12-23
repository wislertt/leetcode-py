# Measure the trimmed problem skills

Status: needs-triage

Every batch subagent reads `problem-creation/SKILL.md` and `test-quality-assurance/SKILL.md` in full. On 2026-12-23 they went from 39,029 and about 12,000 bytes to 19,489 and 5,265, with the special types, premium problems and tags in pages beside the first. Batches after that date measure the trimmed skills.

- Hypothesis: a subagent uses fewer tokens, with no more retries.
- Success: fewer tokens per subagent than the baseline below, and the same share of first-try PASS, over one batch of 50 or more.
- Metric: tokens per subagent and first-try PASS share.

## Comments

- 2026-12-23: batch of 10, interrupted and resumed, 8 subagents before the interruption and 4 after. First-try PASS: 10 of 10. Tokens per subagent: about 52,000, over the 4 agents after the resume, with the skills untrimmed (baseline).
- 2026-12-23: batch of 20, 8 subagents, with the trimmed skills. First-try PASS: 20 of 20. Tokens per subagent: about 45,800 over all 20, and about 43,200 over the 12 whose folder was not wrongly reported as existing.
- 2026-12-23: batch of 35, 8 subagents, with the trimmed skills. First-try PASS: 35 of 35. Tokens per subagent: about 43,900.
- 2026-12-23: batch of 60, 8 subagents, with the trimmed skills. First-try PASS: 60 of 60, leaving out 1 lost attempt. Tokens per subagent: not recorded.
- 2026-12-23, retro: no verdict. The three batches with the trimmed skills passed 115 of 115 on the first try, and tokens per subagent fell from about 52,000 to about 43,900. The one batch of 50 or more recorded no tokens, so the next one has to.
- 2026-12-23: batch of 50, 8 subagents, with the trimmed skills. First-try PASS: 50 of 50. Tokens per subagent: about 42,200 over all 50. 496 problems per hour.
- 2026-12-23: batch of 50, 8 subagents, with the trimmed skills. First-try PASS: 50 of 50. Tokens per subagent: about 41,800 over all 50. 482 problems per hour.
