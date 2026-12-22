---
name: batch-problem-creation
argument-hint: "[count]"
description: Batch creation workflow for multiple LeetCode problems - loops through problem creation, solution implementation, and quality assurance for a specified count. Accepts an optional count (e.g., 10) or the keyword "unscrapable" to drain the not-yet-done queue in unscrapable.py via web-sourced data. Defaults to 5 with neither. Use ONLY when the user explicitly requests batch creation or invokes this skill by name.
---

# Batch Problem Creation

You are the orchestrator. One subagent creates each problem in its own context; you keep the manifest, spawn, run the gates and report. Keep scrape JSON, generation logs and test output out of your context. Send them to files and print a count or a `tail -3`. If you cannot start subagents, create the problems yourself by "Without subagents" in step 2; every other step stays the same.

The count is the number the user gives with the request, 5 when absent. For the keyword `unscrapable`, the count is the number of entries in `UNSCRAPABLE_QUEUE` (`scripts/problem_creation/problem_lists/unscrapable.py`), and the batch takes nothing from another source.

1. **Manifest**: pick and scrape every problem (step 1).
2. **Create**: run one subagent per manifest line, 8 at a time, or as many as your tool allows, if fewer (step 2).
3. **Finalize**: pass the gates in order (step 3).
4. **Summarize**: re-test, report, write the debrief, hand over the commit (step 4).

## 1. Build the manifest

A batch keeps its state in `/tmp/batch_*` until step 4 deletes it. Claim those files first:

```bash
if (set -C; : > /tmp/batch_manifest.txt) 2> /dev/null; then
  find /tmp/ -maxdepth 1 -type f -name 'batch_*' ! -name batch_manifest.txt -delete
  pwd > /tmp/batch_repo.txt
  echo "NEW BATCH"
else
  echo "BATCH EXISTS, started in $(cat /tmp/batch_repo.txt)"
  ls -lt /tmp/batch_* | head -5
fi
```

On `BATCH EXISTS`, delete nothing until you know what that batch is. Ask the user when you do not:

- Still running: stop. Two batches cannot share these files.
- Interrupted, to resume: keep the files. With no `batch_spawned_` file, go on with the block below. Otherwise run `touch /tmp/batch_resumed`, delete the lost agents' markers by "Before you finalize", then go to "Spawn".
- Abandoned: run `rm /tmp/batch_manifest.txt`, then the block above again.

Then run this block, with `{only}` as `unscrapable` for that keyword and `.*` for a count. It appends one `QUEUE <number> <tag> <source> <name>` line per usable problem to `/tmp/batch_manifest.txt`, and prints the ones it could not use:

```bash
M=/tmp/batch_manifest.txt; touch "$M"; ONLY='{only}'
uv run python scripts/problem_creation/next_problem.py --take {count} | grep -E " $ONLY\$" | while read -r N TAG REST; do
  grep -q "^QUEUE $N " "$M" && continue
  SOURCE=${REST##* }   # the last word, because the name can hold spaces
  if [ "$SOURCE" = unscrapable ]; then
    echo "QUEUE $N $TAG unscrapable ${REST% *}" | tee -a "$M"; continue
  fi
  F=/tmp/batch_scrape_$N.json
  uv run lcpy scrape -n "$N" > "$F" 2>&1 < /dev/null
  RESULT=$(python3 -c '
import json, re, sys
text = open(sys.argv[1]).read()
try:
    data = json.loads(text)
except ValueError:
    premium = re.search(r"^Error: Problem \d+ \((\S+)\) is premium", text, re.M)
    missing = re.search(r"^Error: Problem number \d+ not found", text, re.M)
    if premium:
        print("PREMIUM", premium[1])
    else:
        print("NOT_FOUND" if missing else "FAILED", " ".join(text.split())[:200])
else:
    print("QUEUE" if data["python_code"] else "NON_PYTHON", data["slug"])
' "$F")
  if [ "${RESULT%% *}" = QUEUE ]; then
    echo "QUEUE $N $TAG $SOURCE ${RESULT#* }" | tee -a "$M"
  else
    echo "${RESULT%% *} $N ${RESULT#* }"
  fi
done
grep -c '^QUEUE' "$M"
```

Only a `QUEUE` line gets built. File each `NON_PYTHON` and `PREMIUM` number in `unscrapable.py` as `(number, "kebab-name")`, with the name from its line:

- `NON_PYTHON`: a SQL, shell or JavaScript problem, which scrapes with `"python_code": null`. Add it to `NON_PYTHON_PROBLEMS`.
- `PREMIUM`: `lcpy scrape` cannot fetch its statement. Add it at the bottom of `UNSCRAPABLE_QUEUE`, which is in discovery order. The next run of the block returns it as an `unscrapable` line.
- `FAILED`: the lookup failed, which says nothing about the problem. File nothing and retry once. When every number is `FAILED`, the network or LeetCode is blocking you, so stop and tell the user.
- `NOT_FOUND`: LeetCode has no problem with that number. File nothing and tell the user.

Then run the same block with the same count, until the manifest holds `{count}` lines or a run adds none. In the second case the pool is empty, so go on with a smaller batch and tell the user where each lost number went. Finish the manifest before the first spawn, because each created problem changes what `--take` returns.

When the manifest has `unscrapable` lines, read [`web-flow.md`](web-flow.md) and fetch their statements now.

## 2. Create the problems

### Spawn

Keep 8 subagents running, or the number the user gives, or as many as your tool allows, if fewer. On every turn, count the ones still running, from your tool's own list when it has one, and spawn the whole deficit at once. Reports arrive late and in clumps, so one spawn per report lets the count sink.

Take each number from this scan, run in the same turn, and never from memory or by counting up (the manifest has gaps):

```bash
comm -23 <(awk '{print $2}' /tmp/batch_manifest.txt | sort) \
         <(ls /tmp/ | sed -n 's/^batch_spawned_//p' | sort) | sort -n
```

For each number you spawn, run `touch /tmp/batch_spawned_{N}`, then start one subagent with this prompt. It needs file edits and shell commands, and a fresh context that holds none of this conversation. Fill `{N}`, `{TAG}` and `{SCRAPE_PATH}` from the manifest line: `/tmp/batch_scrape_{N}.json`, or `/tmp/batch_scrape_{N}.md` for an `unscrapable` line.

```text
Create LeetCode problem #{N} in this repo. Work autonomously.

First read these files completely, and follow them except where this prompt differs:
- .agents/skills/problem-creation/SKILL.md
- .agents/skills/test-quality-assurance/SKILL.md
If {SCRAPE_PATH} ends in .md, also read "Build from a web statement" in
.agents/skills/batch-problem-creation/web-flow.md.

The statement is in {SCRAPE_PATH}. Do not scrape again. Tag: {TAG}.

1. Write src/leetcode_py/cli/resources/leetcode/json/problems/{problem_name}.json with a python
   script that checks every expected value against a reference implementation and asserts before
   json.dump. At least 12 test cases. _tags is { "list": ["{TAG}"] }, or { "list": [] } when the
   tag is `none`. Leave tags.json5 alone, because the orchestrator inserts the tag.
2. Run `bake p-gen -p {problem_name}`. Fix the JSON, not the generated files, until it is clean.
3. Implement one optimal solution in the generated class in solution.py.
4. Run the QA chain in step 2 of test-quality-assurance, with these three commands in place of
   `bake lint`:
   uv run ruff check leetcode/{problem_name}
   uv run ruff format --check leetcode/{problem_name}
   uv run ty check leetcode/{problem_name}
   Everything must pass, tests included. A p-test run over 1 minute is an infinite loop. Kill it,
   run the cases one by one and fix the cause.
5. Write the exact name of the folder you created under leetcode/ to /tmp/batch_name_{N}.txt.
   Write the name only, not the number.

If the problem already exists in the repo, do not recreate it or change its _tags. Check it
against the steps above, and report PASS with a note that it existed.

Other agents work in this repo at the same time. Touch only your JSON file,
leetcode/{problem_name}/ (and its _backup) and /tmp files named after your problem. Run no
repo-wide command (`bake lint`, `bake check-consistency`, pre-commit), make no commit and write
no debrief.

Report exactly this:
- problem_name: <name>
- status: PASS | FAIL
- tests: <count> passed
- if FAIL: one paragraph with what failed, the error and what you tried
- facts: anything in the skills or the repo that was wrong or missing and cost you a retry, with
  the file it is in, or "none"
```

### Without subagents

Work through the scan in "Spawn" one number at a time: run `touch /tmp/batch_spawned_{N}`, follow the whole prompt above yourself, from its opening rules to its limits, and write its report to `/tmp/batch_report_{N}.txt`. Then handle that report as below before you take the next number. Two things differ:

- "Spawn" and "a fresh subagent" mean you, starting that problem again from its files. That one retry is the only debugging: when it fails too, skip the problem. No subagent is ever still running.
- When your context fills up, stop between two problems. A new session resumes from the `/tmp/batch_*` files (step 1, "Interrupted, to resume"), and the report files keep the `facts` lines for the debrief.

### On each report

- PASS: note its `facts` line for the debrief.
- FAIL: retry once with a fresh subagent whose prompt includes the failure paragraph, then skip the problem and go on. Do not debug it yourself. To skip it, delete the JSON file, the folder its subagents created and its `_backup`, then its state, because step 4 tests every name file:

    ```bash
    sed -i.bak '/^QUEUE {N} /d' /tmp/batch_manifest.txt
    rm -f /tmp/batch_name_{N}.txt /tmp/batch_spawned_{N}
    ```

### Before you finalize

Every manifest line needs a report. A completion notice can get lost, so list the lines with no name file, and also run this when the running count drops with no report:

```bash
comm -23 <(awk '{print $2}' /tmp/batch_manifest.txt | sort) \
         <(ls /tmp/ | sed -n 's/^batch_name_\(.*\)\.txt$/\1/p' | sort) | sort -n
```

For each number listed whose agent is no longer running, run `rm -f /tmp/batch_spawned_{N}`. The scan in "Spawn" then returns it, so spawn it there, under the same cap. When its JSON or folder exists, tell the agent to finish it from what is there. Go on when the list is empty.

## 3. Finalize

Run every gate, in this order.

### 3.1 Names and tags

The first line keeps the batch's end time before you correct any name file:

```bash
[ -e /tmp/batch_end ] || touch -r "/tmp/$(ls -t /tmp/ | grep '^batch_name_' | head -1)" /tmp/batch_end
grep '^QUEUE' /tmp/batch_manifest.txt | while read -r _ N TAG _; do
  NAME=$(cat "/tmp/batch_name_$N.txt")
  if ! echo "$NAME" | grep -qE '^[a-z][a-z0-9_]*$' || [ ! -d "leetcode/$NAME" ] ||
    [ ! -f "src/leetcode_py/cli/resources/leetcode/json/problems/$NAME.json" ]; then
    echo "BAD NAME $N: $NAME"
  fi
done
```

An agent can write the number or a shortened name. Correct each bad file from `leetcode/` until nothing prints. Then insert the tags:

```bash
grep '^QUEUE' /tmp/batch_manifest.txt | while read -r _ N TAG _; do
  [ "$TAG" = none ] && continue
  NAME=$(cat "/tmp/batch_name_$N.txt")
  case "$TAG" in *-*) TAG="\"$TAG\"" ;; esac   # tags.json5 quotes a key with a hyphen
  uv run python scripts/problem_creation/insert_tag.py "$TAG" "$NAME" < /dev/null || echo "NOT INSERTED $N: $NAME"
done
```

The script skips a name its tag already has, so this block is safe to run again. For each `NOT INSERTED` line, do what the message above it says in `src/leetcode_py/cli/resources/leetcode/json/tags.json5`, then run the block again until none prints.

Set the default `problem: str = "..."` in `bakefile.py` to the last problem created, and move each created `unscrapable` entry from `UNSCRAPABLE_QUEUE` to `UNSCRAPABLE_HANDLED`.

### 3.2 Notebooks and lint

```bash
bake nb-to-py && pre-commit run -a
```

Fix and run again until clean. The consistency check compares `playground.py`, so the notebooks are converted first.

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
cp leetcode/<name>/solution.py /tmp/batch_solution_<name>.py
bake p-gen -p <name> -f
cp /tmp/batch_solution_<name>.py leetcode/<name>/solution.py
```

Run 3.2 again after any regeneration.

### 3.5 Consistency

```bash
bake check-consistency > /tmp/batch_consistency.log 2>&1; grep -E 'PASSED|FAILED|Drift:' /tmp/batch_consistency.log
```

This regenerates every problem and takes minutes, so fix all the drift in one pass, by `.agents/skills/consistency-fix/SKILL.md`, before you run it again. No output means it stopped before the comparison, so read the end of the log. If the run was killed, `leetcode/` holds stubs; that skill's "Interrupted-run recovery" restores it.

### 3.6 Stubs

```bash
grep -rl "TODO: Implement" docs/site/problems/ leetcode/*/solution.py | wc -l   # must be 0
```

`git status` cannot show this damage. Fix it by "Class 3" in the consistency-fix skill, solutions before docs.

## 4. Summarize

1. Re-test the batch by the names the agents wrote, which can differ from the slugs:

    ```bash
    if ls /tmp/ | grep -q '^batch_name_'; then
      uv run pytest -q $(awk 'NF {print "leetcode/" $1 "/test_solution.py"}' /tmp/batch_name_*.txt) | tail -3
    else
      echo "nothing to re-test"
    fi
    ```

2. Write what the run learned, by `docs/agents/debrief.md`, to `.tracker/archive/<YYYY-MM-DD>-batch-<first>-<last>.md`, the first and last problem numbers. Its facts are the agents' `facts` lines and your own, such as a step that failed and what it cost, or a wrong or unused line in a skill. Merge repeats into one line with a count. Write no file when there is no fact.
3. Record the metrics. Wall time per problem is the time from the first `batch_spawned_` file to `/tmp/batch_end`, divided by the problems created. When `/tmp/batch_resumed` exists, write "resumed, not comparable" beside it everywhere, because it includes idle time. Its baseline is 26 to 30 s with 8 subagents (2026-09-01, 100 problems, few of them premium). For a run without subagents, write "no subagents, not comparable" instead. For each experiment in `.tracker/backlog/` that this batch measured, add the date, the batch size, the number of subagents (0 without them) and the value of its metric under its `## Comments`.
4. File an idea that changes how a batch runs (concurrency, step order, gates) as `.tracker/backlog/<slug>.md`, by `docs/agents/issue-tracker.md`. Give it `Hypothesis:`, `Success:` and `Metric:` lines, with this batch's value of the metric as the baseline.
5. Report to the user: problems created, failed and skipped with reasons, the result of each gate, the re-test count, the wall time per problem, and the debrief and backlog files.
6. Delete the state, so the next batch can start: `find /tmp/ -maxdepth 1 -type f -name 'batch_*' -delete`.
7. Show a ready-to-paste `git commit` command for the batch. The user stages and commits.

Leave the skills as they are during a batch. A retro turns debriefs and measured experiments into skill edits, with the maintainer's approval.
