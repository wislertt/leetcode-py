# Web flow for unscrapable problems

LeetCode serves no statement for a premium problem, so its text comes from the doocs/leetcode mirror, which carries the current official wording.

## Fetch the statements (orchestrator)

Fetch every statement before the first spawn. `{B}` is the batch's state folder. Use `curl` for it and for the pages below, never a web-reading tool.

```bash
grep '^QUEUE' "{B}/manifest.txt" | while read -r _ N _ SOURCE NAME; do
  [ "$SOURCE" = unscrapable ] || continue
  D=$(printf '%04d-%04d' $((N / 100 * 100)) $((N / 100 * 100 + 99)))
  L="{B}/doocs_$D.txt"
  [ -s "$L" ] || gh api "repos/doocs/leetcode/contents/solution/$D" --jq '.[].name' > "$L" < /dev/null
  FOLDER=$(grep "^0*$N\." "$L")
  F="{B}/scrape_$N.md"
  curl -sf "https://raw.githubusercontent.com/doocs/leetcode/main/solution/$D/${FOLDER// /%20}/README_EN.md" -o "$F" < /dev/null
  echo "$N queue=$NAME real=$FOLDER $(grep -cE '^ +- (Database|Shell|JavaScript)$' "$F") non-python"
done
```

Check each printed line before you spawn it:

- The queue name differs from the real title: correct the hand-entered name in `unscrapable.py` and in the manifest.
- `1 non-python`: move the entry to `NON_PYTHON_PROBLEMS`, delete its manifest line, and run the step 1 block again.
- No file: save `https://leetcode.ca/all/{N}.html` as `{B}/scrape_{N}.md`, which has older wording and often no constraints.

## Build from a web statement (subagent)

- Build the JSON from the fetched text, not from memory, because LeetCode revises statements and signatures.
- The page has only 2 or 3 examples, so you invent most cases. Check them all with a reference implementation (`TreeNode[int].from_list` for trees).
- Design problem (its class is not `Solution`): model the JSON on `design_hit_counter.json`.
- Output that grows exponentially: model the JSON on `n_queens.json`, which compares full sorted lists for small inputs and only the count for large ones.
