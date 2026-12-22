# `next_problem.py` without `--take` finds nothing

- **Stale steering**: every problem list is done, so `scripts/problem_creation/next_problem.py` prints `No missing problems found`, while `--take 1` still returns the lowest number the repo lacks. `.agents/skills/problem-creation/SKILL.md` and `docs/site/contributing/problem-creation.mdx` run it without `--take`.

Seen: 2026-12-22
