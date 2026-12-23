# Web flow for unscrapable problems

LeetCode serves no statement for a premium problem, so its text comes from the web. [`premium.md`](../problem-creation/premium.md) names the two sources.

## Fetch the statements (orchestrator)

Read `premium.md` first, then fetch every statement from its first choice before the first spawn. Use `curl` for it and for the pages below, never a web-reading tool.

```bash
uv run python scripts/problem_creation/batch.py status --list | while read -r N _ SOURCE STATE NAME; do
  [ "$SOURCE" = unscrapable ] && [ "$STATE" = waiting ] || continue
  D=$(printf '%04d-%04d' $((N / 100 * 100)) $((N / 100 * 100 + 99)))
  L=".scratch/batch/doocs_$D.txt"
  [ -s "$L" ] || curl -sf "https://api.github.com/repos/doocs/leetcode/contents/solution/$D" < /dev/null |
    sed -n 's/^ *"name": "\(.*\)",$/\1/p' > "$L"
  FOLDER=$(grep "^0*$N\." "$L")
  F=".scratch/batch/scrape_$N.md"
  curl -sf "https://raw.githubusercontent.com/doocs/leetcode/main/solution/$D/${FOLDER// /%20}/README_EN.md" -o "$F" < /dev/null
  echo "$N queue=$NAME real=$FOLDER $(grep -cE '^ +- (Database|Shell|JavaScript)$' "$F") non-python"
done
```

Check each printed line before you spawn it:

- The queue name differs from the real title: correct the hand-entered name in `unscrapable.py`. The manifest can keep the old one.
- `1 non-python`: move the entry to `NON_PYTHON_PROBLEMS`, run `batch.py skip {N}`, then `batch.py manifest` again as in step 1.
- No file: save the page of the fallback in `premium.md` as `.scratch/batch/scrape_{N}.md`.

## Build from a web statement (subagent)

- Build the JSON from the fetched text, not from memory, because LeetCode revises statements and signatures.
- Take `topics` from LeetCode, which lists them for a premium problem too. The page's own list can be cut off in the middle of a name (`Suffix Automato` in 1062). Print them with the problem's number in place of `1062`:

    ```bash
    uv run python -c "from leetcode_py.tools.scraper import LeetCodeScraper as S; print(*(t['name'] for t in S().get_problem_by_number(1062)['topicTags']), sep=', ')"
    ```

    When the lookup fails twice, use the page's list, and search the other problems' JSON files for each name. Report a name that none of them has.

- An example's explanation in a web copy can be wrong: check each against the reference and correct it.
- Before you replace a mirror's image URL (`fastly.jsdelivr.net/gh/doocs`) with another, `curl` it, and keep it when it answers 200. Otherwise use the `assets.leetcode.com` link.
- The page has only 2 or 3 examples, so you invent most cases. Check them all with a reference implementation (`TreeNode[int].from_list` for trees).
- Design problem (its class is not `Solution`): model the JSON on `design_hit_counter.json`.
- Output that grows exponentially: model the JSON on `n_queens.json`, which compares full sorted lists for small inputs and only the count for large ones.
