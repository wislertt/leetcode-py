<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# AGENTS.md

leetcode-py is a public LeetCode practice environment: a Python package (`leetcode-py-sdk` on PyPI, with the `lcpy` CLI) that generates problem folders, plus a collection of solved problems. Every file in `leetcode/<problem>/` except the solution must match its JSON template in `src/leetcode_py/cli/resources/leetcode/json/problems/`, so fix drift in the JSON, not in the generated file.

## Commands

- Quick automated checks (before you commit): `bake lint`.
- Automated checks (before you open a pull request): `bake lint --all-tiers`, then `bake test`.
- Read `CONTRIBUTING.md` before running any other command.

## Read before

- Read `CODING_STANDARDS.md` before writing code or reviewing a diff.
- Read `docs/agents/steering.md` before editing a Steering file.
- Read "Problem folders" and "Tests" in `CODING_STANDARDS.md` before adding or changing a problem.

## Rules

- Enter discussion mode when a message starts with `D:`, and leave it only on `XD:`. In discussion mode, analyse and suggest, and change no code.
- Test one problem with `bake p-test -p <problem_name>`, and everything with `bake test`.

## Agent skills

- **Issue tracker**: local markdown in `.tracker/`, committed. Read `docs/agents/issue-tracker.md` before reading or writing a spec or ticket.
- **Triage labels**: canonical names, unchanged. Read `docs/agents/triage-labels.md` before labelling a ticket.
- **Domain docs**: multi-context. Read `docs/agents/domain.md` before naming a new class, command, option or step, or exploring code.
- **Debrief**: every session that changes the repo writes one before it reports its work done, unless it has no fact to report. Read `docs/agents/debrief.md` before writing it.
- **Retro**: read "Running a retro" in `docs/agents/steering.md` before a retro; it replaces steps 2 to 4 of the retro skill, so its step 1 (load `writing-for-agents`) still runs.
