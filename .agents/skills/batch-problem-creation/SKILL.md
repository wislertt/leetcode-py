---
name: batch-problem-creation
argument-hint: "[count]"
description: Batch creation workflow for multiple LeetCode problems - loops through problem creation, solution implementation, and quality assurance for a specified count. Accepts an optional count (e.g., 10) or the keyword "unscrapable" to drain the not-yet-done queue in unscrapable.py via web-sourced data. Defaults to 5 with neither. Use ONLY when the user explicitly requests batch creation or invokes this skill by name.
---

# Batch Problem Creation

You are the orchestrator. One subagent creates each problem in its own context; you fill the manifest, spawn and report, and a fresh subagent runs the gates. Keep generation logs and test output out of your context. Send them to files and print a count or a `tail -3`. If you cannot start subagents, create the problems yourself by "Without subagents" in step 2, and run steps 3 and 4 yourself.

The count is the number the user gives with the request, 5 when absent. For the keyword `unscrapable`, the batch is the whole `UNSCRAPABLE_QUEUE` (`scripts/problem_creation/problem_lists/unscrapable.py`) and takes nothing from another source.

1. **Manifest**: pick and scrape every problem (step 1).
2. **Create**: run one subagent per problem, 8 at a time, or as many as your tool allows, if fewer (step 2).
3. **Finalize**: pass the gates in order (step 3).
4. **Summarize**: re-test, record what the run learned, stage the commit, report, delete the state once committed (step 4).

`batch.py` below means `uv run python scripts/problem_creation/batch.py`, run from the repo root. It alone writes the batch's state, and its messages say what to do next. The state is in `.scratch/batch`, because git ignores that folder and `bake clean` keeps it.

## 1. Build the manifest

Run `batch.py claim`. On `UNCOMMITTED CHANGES`, show the user the list it prints and stop, because the user decides what to commit or stash. From the claim to the commit, the worktree belongs to the batch: ask the user to edit in another one meanwhile, because steps 3 and 4 rewrite and stage whole files.

On `BATCH EXISTS`, find out what that batch is before you change anything, and ask the user when you cannot tell:

- Still running: stop. Two batches cannot share a worktree.
- Committed (`batch.py status` shows every problem done or skipped, and the last commits hold them): run `batch.py abandon --yes` and claim again.
- Interrupted, to resume: do "Stop every subagent" in step 2, then run `batch.py claim --resume`. It logs every running attempt as `LOST`, and the next attempt would share a folder with a worker still alive. Run each `finish` command it prints. Those attempts wrote a complete report and stopped before they logged it. With no problem done or failed yet, run `batch.py manifest` with no count, which fills the manifest to the count the batch saved. When it has none, ask the user for the count. Otherwise go to "Spawn".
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

Keep 8 subagents running, or the number the user gives, or as many as your tool allows, if fewer. Start each one so that its report reaches you while the others still run (in the background, when your tool has that), and refill its slot on that report, not when the group has ended. On every turn, count the ones still running, from your tool's own list when it has one, and spawn the whole deficit at once: reports arrive late and in clumps, so one spawn per report lets the count sink.

Take each number from the `waiting` lines of `batch.py status`, run in the same turn, and never from memory or by counting up (the manifest has gaps). A number that failed is a retry, so read "On each report" before you spawn it.

Run `batch.py spawn {N}...` with those numbers. It prints one line per attempt, which ends in the attempt's token. Start one subagent for each and give it that line as its whole prompt, unchanged. It needs file edits and shell commands, and a fresh context that holds none of this conversation.

The line tells the subagent to run `batch.py start {TOKEN}`, which starts its clock and prints its full prompt: [`agent-prompt.md`](agent-prompt.md), filled by `spawn` with the worktree, the statement, the tag, the files an earlier attempt left and its report. To change what every agent is told, edit that file.

### Without subagents

Spawn one waiting number at a time, run the command in its line and follow the whole prompt it prints yourself. Then handle its report as below before you take the next number. Two things differ:

- "A fresh subagent" means you, starting that problem again from its files. That one retry is the only debugging: when it fails too, skip the problem.
- When your context fills up, stop between two problems. A new session resumes the batch (step 1).

### On each report

`batch.py finish` logs PASS or FAIL only when the attempt's report is in `.scratch/batch/reports/{TOKEN}.md`, so take the result from `status`, not from the subagent's reply, and keep no notes of your own.

- PASS: nothing to do.
- FAIL: `status` shows the number as waiting, failed 1 time. Spawn it once more: its new prompt holds the failed report. When it has failed 2 times, run `batch.py skip {N}` and go on. Do not debug it yourself.

### Lost subagents

`batch.py status` lists the running attempts by token. Compare them with the subagents still running whenever that count drops with no report, and before you finalize. For an attempt whose subagent has ended, run `batch.py finish {TOKEN}` with the `status` in its report when the line says `report written`, or `LOST` when it does not or when `finish` refuses that status. `not started` means that the subagent has not run its command yet. Then spawn a lost number again: `LOST` does not use up its one retry.

### Stop every subagent

Do this before step 3, and before every `batch.py claim --resume` and `batch.py abandon`. A subagent can write after its report, and one logged as `LOST` can still be alive. The gates miss most of what it writes after them, so wrong content reaches the commit, and after `abandon` its files stay behind.

Stop every subagent this batch started, with your tool, then read the tool's list and confirm that none still runs. When your tool cannot stop one, wait until it ends. When you cannot see them, as with those of an earlier session, ask the user to end that session and confirm it.

Go on to step 3 when `status` shows nothing running and nothing waiting, and you have confirmed that no subagent runs.

### Hand off steps 3 and 4

By now your context holds every spawn and report: one orchestrator of 50 problems reached 124k tokens here and could not go on to finish. Start one fresh subagent and have it carry out steps 3 and 4 of this file. Give it:

- the worktree, and that the batch's state is in `.scratch/batch`
- the counts: problems asked for, created, failed and skipped, and subagents run
- your own facts for the debrief (item 3 of step 4), and what the report of item 7 needs from steps 1 and 2, such as a lost number

It cannot reach the user. Where steps 3 and 4 say to ask or show the user, it returns that to you, and you pass the answer back. Show the user its report and its commit command.

## 3. Finalize

Run every gate, in this order.

To give up on a problem after 3.2 has staged it, run `batch.py skip {N}`: it refuses and prints the `git restore --staged` command that unstages its files. Run that command, then the skip again. Then take its name out of `tags.json5` and run the gates again from 3.2.

### 3.1 Tags

Insert the tags:

```bash
uv run python scripts/problem_creation/batch.py status --list | while read -r N TAG _ STATE NAME; do
  [ "$STATE" = done ] && [ "$TAG" != none ] || continue
  uv run python scripts/problem_creation/insert_tag.py "$TAG" "$NAME" < /dev/null || echo "NOT INSERTED $N: $NAME"
done
```

The block is safe to run again. `NOT INSERTED` means that `src/leetcode_py/cli/resources/leetcode/json/tags.json5` has no block for that tag: correct the cause, then run the block again until none prints.

Set the default `problem: str = "..."` in `bakefile.py` to the name in the last `done` line of `batch.py status --list`, and move each created `unscrapable` entry from `UNSCRAPABLE_QUEUE` to `UNSCRAPABLE_HANDLED`.

### 3.2 Notebooks and lint

```bash
bake nb-to-py && uv run python scripts/problem_creation/batch.py stage && pre-commit run -a
```

The first `pre-commit run -a` of a batch normally fails, because its hooks format the new READMEs and write the docs pages. Run the whole line again, which stages what they wrote. What still fails in the second run is a real defect: fix it and run the whole line again until clean. When a lost subagent left a `_backup` folder, `stage` moves it into the batch's state, after it puts the solution back if the problem holds a stub.

The hooks skip a new file until it is staged. The consistency check compares `playground.py`, so the notebooks are converted first.

### 3.3 Tag sync

```bash
uv run python scripts/problem_creation/update_tags.py
```

Pass: `No changes found in any of the specified tags.` For a `Missing` line, follow `.agents/skills/update-tags/SKILL.md`. Show a `Removed` line to the user and change nothing, because only the user decides on a curated list.

### 3.4 Test case count

```bash
bake check-test-cases
```

CI runs the same command, and it fails a problem with 10 cases or fewer. Add checked cases to the JSON, then rebuild the other files with this command, because `bake p-gen -p <name> -f` overwrites `solution.py` with a stub:

```bash
uv run python scripts/problem_creation/batch.py regenerate <name>
```

It never writes `solution.py`, and it puts the other files back when it fails. Run 3.2 again after any regeneration, because it formats the new files.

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

`git status` cannot show this damage. Fix it by "Stub content" in the consistency-fix skill.

## 4. Summarize

1. Re-test the batch. When a test fails, fix that problem and go back to 3.2, because its docs page shows the broken solution. With no `done` problem, skip this, because pytest without a path runs every test:

    ```bash
    uv run pytest -q $(uv run python scripts/problem_creation/batch.py status --list |
      awk '$4 == "done" { print "leetcode/" $5 "/test_solution.py" }') | tail -3
    ```

2. Find out whose run this is. The maintainer's run writes the `.tracker/` files of items 3 to 5. A contribution needs none ("Tickets" in `CONTRIBUTING.md`), so there put the same facts, metrics and ideas in the report of item 7 and write nothing in `.tracker/`. It is a contribution when `git remote get-url origin` does not name `wislertt/leetcode-py`, or when the user says so. Ask when you cannot tell.
3. Write what the run learned, by `docs/agents/debrief.md`, to `.tracker/archive/<YYYY-MM-DD>-batch-<first>-<last>.md`, the first and last problem numbers. Its facts are what `batch.py facts` prints, from the agents' reports, and your own, such as a step that failed and what it cost, or a wrong or unused line in a skill. Merge repeats into one line with a count. Write no file when there is no fact.
4. Record the metrics that `batch.py summary` prints. The baseline is 482 to 496 problems per hour with 8 Sonnet subagents (2026-12-23, two batches of 50). Beside the rate of a resumed batch, write "resumed, not comparable" everywhere, because it includes idle time. For a run without subagents, write "no subagents, not comparable". For each experiment in `.tracker/backlog/` that this batch measured, add the date, the batch size, the number of subagents (0 without them) and the value of its metric under its `## Comments`.
5. File an idea that changes how a batch runs (concurrency, step order, gates) as `.tracker/backlog/<slug>.md`, by `docs/agents/issue-tracker.md`. Give it `Hypothesis:`, `Success:` and `Metric:` lines, with this batch's value of the metric as the baseline.
6. Stage the commit: run `batch.py stage`, then `git add` these, each only when this batch changed it: `tags.json5`, `unscrapable.py`, `bakefile.py` and the `.tracker/` files of items 3 to 5. Then run `pre-commit run`, and fix, stage and run again until clean, because gitleaks reads only staged files and these were not staged in 3.2. Name anything `git status --short` still shows as unstaged to the user, and leave it.
7. Report to the user: problems created, failed and skipped with reasons, the result of each gate, the re-test count, the problems per hour, and the debrief and backlog files, or in a contribution what they would hold.
8. Check that `batch.py abandon`, which only lists, names no problem's files. Then show the user a ready-to-paste command that commits and, only when the commit succeeds, deletes the state, so a commit that a hook refuses can still be staged again:

    ```bash
    git commit -m "<message>" && uv run python scripts/problem_creation/batch.py abandon --yes
    ```

    The user commits. When the commit fails, fix the cause, repeat item 6 and give the same command again.

Leave the skills as they are during a batch. A retro turns debriefs and measured experiments into skill edits, with the maintainer's approval.
