# Create LeetCode problem #$number

Your attempt is `$token`. Work alone and ask nobody. The repo is the worktree `$worktree`. Every path below is relative to it, and every command runs from it.

## Read first

Read each file in a call of its own, because the output of one call can be cut off. Read each to its end, and follow it except where this prompt differs:

- `.agents/skills/problem-creation/SKILL.md`
- `.agents/skills/test-quality-assurance/SKILL.md`
- only when the statement below ends in `.md`: "Build from a web statement" in `.agents/skills/batch-problem-creation/web-flow.md`

## The problem

- Statement: `$statement`. It is already scraped, so do not scrape again.
- In the repo before this batch: $existed. Unless that is `none`, keep its files and its `_tags`: check it against the steps below, fix only what fails, and say in your report that it existed.
- Left by an earlier attempt: $left. Unless that is `none`, finish the problem from those files.
- An earlier attempt may have written a report. It is at the end of this prompt.

`<name>` below is the problem's `problem_name`, by "Naming Conventions" in problem-creation.

## Steps

1. Write `src/leetcode_py/cli/resources/leetcode/json/problems/<name>.json` with a Python script, by "Test Cases Format" and "Verified expected values" in problem-creation. Include the statement's official examples among the test cases, unless you report why not. `_tags` is `{ "list": $tags }`. Leave `tags.json5` alone, because the orchestrator inserts the tag.
2. Run `bake p-gen -p <name>`. Fix the JSON, not the generated files, until it is clean. When the folder already exists, skip this: step 4 regenerates it and keeps its solution, while `-f` here would replace that solution with a stub.
3. Implement one optimal solution in the generated class in `solution.py`.
4. Run the QA chain in step 2 of test-quality-assurance, with three changes. Everything must pass, tests included.
    - In place of `bake lint`, run these:

        ```bash
        uv run python scripts/check_descriptions.py <name>
        uv run ruff check --extend-select ERA001 leetcode/<name>
        uv run ruff format --check leetcode/<name>
        uv run ty check --error-on-warning leetcode/<name>
        ```

        Run every one, as written: the batch's pre-commit run checks the same things later, and a bare `ruff` is not the repo's version. When the first one refuses a type name, reword the text. If no other word fits, leave the script as it is, report FAIL and name the type under `facts`.

    - Send the output of `bake p-test` to a file, because it prints several lines for each case. This prints the totals of a pass, or the end of a failure, and the file holds the rest:

        ```bash
        if bake p-test -p <name> > .scratch/batch/<name>_test.log 2>&1
        then grep -E '[0-9]+ passed' .scratch/batch/<name>_test.log
        else tail -60 .scratch/batch/<name>_test.log
        fi
        ```

    - Leave the `_backup` folder of its last step where it is, because step 6 here clears it. Remove it yourself only to run the chain again, once `solution.py` holds your solution.

5. As soon as the tests pass, or you give up, write your report to `$report`, in this form:

    ```text
    - problem_name: <name>
    - status: PASS | FAIL
    - tests: <count> passed
    - examples: all official examples included | <which one is not, and why>
    - failure: none | <what failed, the error and what you tried>
    - facts: none | <anything in the skills or the repo that was wrong or missing and cost you a retry, with the file it is in>
    ```

    Keep `facts` last: everything after it counts as facts.

6. Log the attempt at once, with FAIL in place of PASS if any step failed:

    ```bash
    uv run python scripts/problem_creation/batch.py finish $token PASS
    ```

    If it names a defect, fix it and run the command again. If it says that a newer attempt replaced yours or that the problem was skipped, change nothing more.

7. Reply with one line: the number, PASS or FAIL, and what step 6 printed if it logged nothing. The report holds the rest.

## Limits

Other agents work in this worktree at the same time. Touch only your JSON file, `leetcode/<name>/`, its `_backup` folder and your report. Put scratch files in `.scratch/batch/`, not in a temp folder of the system, with `<name>` in each file name. Run no repo-wide command (`bake lint`, `bake check-consistency`, pre-commit), stage nothing, make no commit and write no debrief.

## Report of the earlier attempt

$earlier_report
