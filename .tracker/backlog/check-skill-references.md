# Check that skills and docs name only things that exist

Status: needs-triage

Five debriefs dated 2026-12-22 and 2026-12-23 found skill or docs text that the repo contradicts: a dead path, a wrong tool name, a `bake` command that does not exist, a wrong placeholder. Each was fixed by hand after a review found it. No check looks for them.

Add one test in `tests/repo/` that fails when:

- a repo path in `.agents/skills/` or the hand-written pages of `docs/site/` does not exist. A path that only a run creates needs an allowlist: `.cache/`, `playground.ipynb`, and a script path relative to its skill.
- a `bake <command>` there is not a command of the bakebook.
- a folder in `.agents/skills/` has no symlink in `.claude/skills/`.
- the `is premium` and `not found` patterns in `.agents/skills/batch-problem-creation/SKILL.md` do not match the messages of `src/leetcode_py/tools/scraper.py`.
