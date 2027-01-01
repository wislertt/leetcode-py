<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# AGENTS.md

leetcode-py is a public LeetCode practice environment: a Python package (`leetcode-py-sdk` on PyPI, with the `lcpy` CLI) that generates problem folders, plus solved problems. Every file in `leetcode/<problem>/` except the solution must match its JSON template in `src/leetcode_py/cli/resources/leetcode/json/problems/`, so fix drift in the JSON, not in the generated file.

## Commands

- Quick automated checks (before you commit): `bake lint`.
- Automated checks (before you open a pull request): `bake test`. Leave `bake lint --all-tiers` to the pull request's CI. Run it locally only to reproduce a CI failure or when CI does not run it.
- Read `CONTRIBUTING.md` before running any other command.

## Read before

- Read `CODING_STANDARDS.md` before writing code or reviewing a diff.
- Read `docs/agents/steering.md` before editing a Steering file.
- Read "Problem folders" and "Tests" in `CODING_STANDARDS.md` before adding or changing a problem.

## Rules

- Enter discussion mode when a message starts with `D:`, and leave it only on `XD:`. In discussion mode, analyse and suggest, and change no code.
- A problem PR follows `CONTRIBUTING.md`: no `bake test`, and no `.tracker/` file from a fork.

## Agent skills

- **Issue tracker**: local markdown in `.tracker/`, committed. Read `docs/agents/issue-tracker.md` before reading or writing a spec or ticket.
- **Triage labels**: canonical names, unchanged. Read `docs/agents/triage-labels.md` before labelling a ticket.
- **Domain docs**: multi-context. Read `docs/agents/domain.md` before naming a new class, command, option or step, or exploring code.
- **Debrief**: every session that changes the repo writes one before it reports its work done, unless it has no fact to report. Read `docs/agents/debrief.md` before writing it.
- **Retro**: read "Running a retro" in `docs/agents/steering.md` before acting on "run retro", and follow it. When the `retro` skill is installed, first open its skill file and do its step 1 (load `writing-for-agents`). "Running a retro" replaces its steps 2 to 4. Without the skill, follow "Running a retro" alone.
