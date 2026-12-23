---
name: batch-problem-creation
argument-hint: "[count]"
description: Batch creation workflow for multiple LeetCode problems - loops through problem creation, solution implementation, and quality assurance for a specified count. Accepts an optional count (e.g., 10) or the keyword "unscrapable" to drain the not-yet-done queue in unscrapable.py via web-sourced data. Defaults to 5 with neither. Use ONLY when the user explicitly requests batch creation or invokes this skill by name.
---

# Batch Problem Creation

You are the orchestrator. One subagent creates each problem in its own context; you fill the manifest, spawn, run the gates and report. Keep generation logs and test output out of your context. Send them to files and print a count or a `tail -3`. If you cannot start subagents, create the problems yourself by "Without subagents" in step 2; every other step stays the same.

The count is the number the user gives with the request, 5 when absent. For the keyword `unscrapable`, the batch is the whole `UNSCRAPABLE_QUEUE` (`scripts/problem_creation/problem_lists/unscrapable.py`) and takes nothing from another source.

1. **Manifest**: pick and scrape every problem (step 1).
2. **Create**: run one subagent per problem, 8 at a time, or as many as your tool allows, if fewer (step 2).
3. **Finalize**: pass the gates in order (step 3).
4. **Summarize**: re-test, record what the run learned, stage the commit, report (step 4).

`batch.py` below means `uv run python scripts/problem_creation/batch.py`, run from the repo root. It alone writes the batch's state, and its messages say what to do next. The state is in `.scratch/batch`, because git ignores that folder and `bake clean` keeps it.

## 1. Build the manifest

Run `batch.py claim`. On `UNCOMMITTED CHANGES`, show the user the list it prints and stop, because the user decides what to commit or stash. From the claim to the commit, the worktree belongs to the batch: ask the user to edit in another one meanwhile, because steps 3 and 4 rewrite and stage whole files.

On `BATCH EXISTS`, find out what that batch is before you change anything, and ask the user when you cannot tell:

- Still running: stop. Two batches cannot share a worktree.
- Interrupted, to resume: do "Stop every subagent" in step 2, then run `batch.py claim --resume`. It logs every running attempt as `LOST`, and the next attempt would share a folder with a worker still alive. With no problem done or failed yet, run `batch.py manifest` with no count, which fills the manifest to the count the batch saved. When it has none, ask the user for the count. Otherwise go to "Spawn".
- Abandoned: do "Stop every subagent" in step 2, run `batch.py abandon`, check its list, then `batch.py abandon --yes` and claim again. It keeps the problems that passed and edits to tracked files, such as numbers filed in `unscrapable.py`. `claim` refuses any uncommitted change, so the user first commits or removes these and whatever else it lists.

Then run `batch.py manifest {count}`, or `batch.py manifest --unscrapable` for that keyword. It scrapes each pick and prints one line for it. Only a `QUEUE` line gets built. File each `NON_PYTHON` and `PREMIUM` number in `unscrapable.py` as `(number, "kebab-name")`, with the name from its line:

- `NON_PYTHON`: a SQL, shell or JavaScript problem. Add it to `NON_PYTHON_PROBLEMS`.
- `PREMIUM`: LeetCode does not give its statement. Add it at the bottom of `UNSCRAPABLE_QUEUE`, which is in discovery order. The next `manifest` run returns it as a `QUEUE` line.
- `FAILED`: the lookup failed, which says nothing about the problem. File nothing and retry once. When every number is `FAILED`, the network or LeetCode is blocking you, so stop and tell the user.
- `NOT_FOUND`: LeetCode has no problem with that number. File nothing and tell the user. Another number takes its place.

Run `batch.py manifest` again, with no count, until the manifest holds the count, or the run prints only its total and `FAILED` numbers you already retried. In the second case, go on with a smaller batch and tell the user where each lost number went. Finish the manifest before the first spawn, because each created problem changes what the picker returns.

When `batch.py status --list` shows an `unscrapable` source, read [`web-flow.md`](web-flow.md) and fetch those statements now.

## 2. Create the problems

### Spawn

Keep 8 subagents running, or the number the user gives, or as many as your tool allows, if fewer. On every turn, count the ones still running, from your tool's own list when it has one, and spawn the whole deficit at once. Reports arrive late and in clumps, so one spawn per report lets the count sink.

Take each number from the `waiting` lines of `batch.py status`, run in the same turn, and never from memory or by counting up (the manifest has gaps). A number that failed is a retry, so read "On each report" before you spawn it.

Run `batch.py spawn {N}...` with those numbers. It prints one line per attempt. For each, start one subagent with the prompt below, filled from its line: `{TOKEN}` is `attempt`, `{TAG}` is `tag`, `{STATEMENT}` is `statement` and `{LEFT}` is `left`. The subagent needs file edits and shell commands, and a fresh context that holds none of this conversation.

```text
Create LeetCode problem #{N} in this repo. Work autonomously.

First read these files completely, and follow them except where this prompt differs:
- .agents/skills/problem-creation/SKILL.md
- .agents/skills/test-quality-assurance/SKILL.md
If {STATEMENT} ends in .md, also read "Build from a web statement" in
.agents/skills/batch-problem-creation/web-flow.md.

The statement is in {STATEMENT}. Do not scrape again. Tag: {TAG}.
Left by an earlier attempt: {LEFT}. Unless that is `none`, finish the problem from those files.

1. Write src/leetcode_py/cli/resources/leetcode/json/problems/{problem_name}.json with a python
   script that checks every expected value against a reference implementation and asserts before
   json.dump. At least 12 test cases, the statement's official examples among them unless you
   report why not. _tags is { "list": ["{TAG}"] }, or { "list": [] } when the
   tag is `none`. Leave tags.json5 alone, because the orchestrator inserts the tag.
2. Run `bake p-gen -p {problem_name}`. Fix the JSON, not the generated files, until it is clean.
   If an earlier attempt left the folder, skip this: step 4 regenerates it and keeps its solution,
   while `-f` here would replace that solution with a stub.
3. Implement one optimal solution in the generated class in solution.py.
4. Run the QA chain in step 2 of test-quality-assurance, with these three commands in place of
   `bake lint`:
   uv run ruff check --extend-select ERA001 leetcode/{problem_name}
   uv run ruff format --check leetcode/{problem_name}
   uv run ty check --error-on-warning leetcode/{problem_name}
   Everything must pass, tests included. A p-test run over 1 minute is an infinite loop. Kill it,
   run the cases one by one and fix the cause.
5. Last of all, log the attempt, with FAIL in place of PASS if any step failed:
   uv run python scripts/problem_creation/batch.py finish {TOKEN} PASS
   If it names a defect, fix it and run the command again. If it says that a newer attempt
   replaced yours or that the problem was skipped, change nothing more and report that.

If the repo already had the problem before this batch, do not recreate it or change its _tags.
Check it against the steps above, and report PASS with a note that it existed.

Other agents work in this repo at the same time. Touch only your JSON file and
leetcode/{problem_name}/ (and its _backup). Put scratch files in .scratch/batch/, not /tmp, with
{problem_name} in each file name. Run no repo-wide command (`bake lint`,
`bake check-consistency`, pre-commit), make no commit and write no debrief.

Report exactly this:
- problem_name: <name>
- status: PASS | FAIL
- tests: <count> passed
- examples: all official examples included | <which one is not, and why>
- if FAIL: one paragraph with what failed, the error and what you tried
- facts: anything in the skills or the repo that was wrong or missing and cost you a retry, with
  the file it is in, or "none"
```

### Without subagents

Spawn one waiting number at a time, follow the whole prompt above yourself, from its opening rules to its limits, and write its report to `.scratch/batch/report_{N}.txt`. Then handle that report as below before you take the next number. Two things differ:

- "A fresh subagent" means you, starting that problem again from its files. That one retry is the only debugging: when it fails too, skip the problem.
- When your context fills up, stop between two problems. A new session resumes the batch (step 1), and the report files keep the `facts` lines for the debrief.

### On each report

- PASS: note its `facts` line for the debrief.
- FAIL: `status` shows the number as waiting, failed 1 time. Retry once with a fresh subagent whose prompt includes the failure paragraph. When it has failed 2 times, run `batch.py skip {N}` and go on. Do not debug it yourself.

### Lost subagents

`batch.py status` lists the running attempts by token. Compare them with the subagents still running whenever that count drops with no report, and before you finalize. For an attempt whose subagent has ended, run `batch.py finish {TOKEN}` with the result its report gave, or `LOST` when it left no report. Then spawn a lost number again: `LOST` does not use up its one retry.

### Stop every subagent

Do this before step 3, and before every `batch.py claim --resume` and `batch.py abandon`. A subagent can write after its report, and one logged as `LOST` can still be alive. The gates miss most of what it writes after them, so wrong content reaches the commit, and after `abandon` its files stay behind.

Stop every subagent this batch started, with your tool, then read the tool's list and confirm that none still runs. When your tool cannot stop one, wait until it ends. When you cannot see them, as with those of an earlier session, ask the user to end that session and confirm it.

Go on to step 3 when `status` shows nothing running and nothing waiting, and you have confirmed that no subagent runs.

## 3. Finalize

Run every gate, in this order.

To give up on a problem after 3.2 has staged it, unstage its folder, JSON file and docs page with `git restore --staged` before `batch.py skip {N}`, which leaves staged files in place. Then take its name out of `tags.json5` and run the gates again from 3.2.

### 3.1 Backups and tags

```bash
LIST=$(uv run python scripts/problem_creation/batch.py status --list) &&
  printf '%s\n' "$LIST" | while read -r _ _ _ _ NAME; do
    git status --porcelain -- "leetcode/${NAME//-/_}_backup" < /dev/null
  done
```

No output with exit 0 means no backup. A `??` line is a backup this batch made: its problem is in the manifest, and the folder is untracked although the claim found a clean tree. It comes from a lost subagent that was checking a problem the repo already had. For each printed folder, when `solution.py` in the problem's own folder is a stub, copy the backup's over it, then delete the backup. Leave any other `*_backup` folder as it is, because it is the user's.

Next, insert the tags:

```bash
uv run python scripts/problem_creation/batch.py status --list | while read -r N TAG _ STATE NAME; do
  [ "$STATE" = done ] && [ "$TAG" != none ] || continue
  case "$TAG" in *-*) TAG="\"$TAG\"" ;; esac   # tags.json5 quotes a key with a hyphen
  uv run python scripts/problem_creation/insert_tag.py "$TAG" "$NAME" < /dev/null || echo "NOT INSERTED $N: $NAME"
done
```

The block is safe to run again. For each `NOT INSERTED` line, do what the message above it says in `src/leetcode_py/cli/resources/leetcode/json/tags.json5`, then run the block again until none prints.

Set the default `problem: str = "..."` in `bakefile.py` to the last problem created, and move each created `unscrapable` entry from `UNSCRAPABLE_QUEUE` to `UNSCRAPABLE_HANDLED`.

### 3.2 Notebooks and lint

```bash
bake nb-to-py && uv run python scripts/problem_creation/batch.py stage && pre-commit run -a
```

Fix and run the whole line again until clean. The hooks skip a new file until it is staged. The consistency check compares `playground.py`, so the notebooks are converted first.

### 3.3 Tag sync

```bash
uv run python scripts/problem_creation/update_tags.py
```

Pass: `No changes found in any of the specified tags.` For a `Missing` line, follow `.agents/skills/update-tags/SKILL.md`. Show a `Removed` line to the user and change nothing, because only the user decides on a curated list.

### 3.4 Test case count

```bash
bake check-test-cases
```

CI runs the same command, and it fails a problem with 10 cases or fewer. Add checked cases to the JSON, then regenerate with the solution backed up, because `bake p-gen -p <name> -f` overwrites `solution.py` with a stub:

```bash
S=".scratch/batch/regen/<name>.py"
mkdir -p "${S%/*}"
[ -e "$S" ] || cp leetcode/<name>/solution.py "$S"   # a saved copy means solution.py may be a stub
bake p-gen -p <name> -f
mv "$S" leetcode/<name>/solution.py
```

If this block stops halfway, run it again from the top. Run 3.2 again after any regeneration.

### 3.5 Consistency

```bash
L=.scratch/batch/consistency.log
bake check-consistency > "$L" 2>&1; grep -E 'PASSED|FAILED|Drift:' "$L"
```

This regenerates every problem and takes minutes, so fix all the drift in one pass, by `.agents/skills/consistency-fix/SKILL.md` before you run it again. No output means it stopped before the comparison, so read the end of the log. If the run was killed, `leetcode/` holds stubs; that skill's "Interrupted-run recovery" restores it.

### 3.6 Stubs

```bash
grep -rl "TODO: Implement" docs/site/problems/ leetcode/*/solution.py | wc -l   # must be 0
```

`git status` cannot show this damage. Fix it by "Class 3" in the consistency-fix skill, solutions before docs.

## 4. Summarize

1. Re-test the batch. When a test fails, fix that problem and go back to 3.2, because its docs page shows the broken solution. With no `done` problem, skip this, because pytest without a path runs every test:

    ```bash
    uv run pytest -q $(uv run python scripts/problem_creation/batch.py status --list |
      awk '$4 == "done" { print "leetcode/" $5 "/test_solution.py" }') | tail -3
    ```

2. Find out whose run this is. The maintainer's run writes the `.tracker/` files of items 3 to 5. A contribution needs none ("Tickets" in `CONTRIBUTING.md`), so there put the same facts, metrics and ideas in the report of item 7 and write nothing in `.tracker/`. It is a contribution when `git remote get-url origin` does not name `wislertt/leetcode-py`, or when the user says so. Ask when you cannot tell.
3. Write what the run learned, by `docs/agents/debrief.md`, to `.tracker/archive/<YYYY-MM-DD>-batch-<first>-<last>.md`, the first and last problem numbers. Its facts are the agents' `facts` lines and your own, such as a step that failed and what it cost, or a wrong or unused line in a skill. Merge repeats into one line with a count. Write no file when there is no fact.
4. Record the metrics that `batch.py summary` prints. The baseline is 120 to 138 problems per hour with 8 subagents (2026-09-01, 100 problems, few of them premium). Beside the rate of a resumed batch, write "resumed, not comparable" everywhere, because it includes idle time. For a run without subagents, write "no subagents, not comparable". For each experiment in `.tracker/backlog/` that this batch measured, add the date, the batch size, the number of subagents (0 without them) and the value of its metric under its `## Comments`.
5. File an idea that changes how a batch runs (concurrency, step order, gates) as `.tracker/backlog/<slug>.md`, by `docs/agents/issue-tracker.md`. Give it `Hypothesis:`, `Success:` and `Metric:` lines, with this batch's value of the metric as the baseline.
6. Stage the commit: run `batch.py stage`, then `git add` these, each only when this batch changed it: `tags.json5`, `unscrapable.py`, `bakefile.py` and the `.tracker/` files of items 3 to 5. Then run `pre-commit run`, and fix, stage and run again until clean, because gitleaks reads only staged files and these were not staged in 3.2. Name anything `git status --short` still shows as unstaged to the user, and leave it.
7. Report to the user: problems created, failed and skipped with reasons, the result of each gate, the re-test count, the problems per hour, and the debrief and backlog files, or in a contribution what they would hold.
8. Delete the state, so the next batch can start. `stage` and `summary` need it, so this comes after them: check that `batch.py abandon` lists no problem's files, then run `batch.py abandon --yes`.
9. Show a ready-to-paste `git commit` command for the batch. The user commits.

Leave the skills as they are during a batch. A retro turns debriefs and measured experiments into skill edits, with the maintainer's approval.
