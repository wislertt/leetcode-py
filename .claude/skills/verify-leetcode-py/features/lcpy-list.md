# lcpy list

## Sub-features

- Every problem, by tag (`-t`), by difficulty (`-d`), and both.
- An unknown tag or difficulty.

## How to get to it (user POV)

`lcpy list`, to find a number or slug for `lcpy gen`.

## Driving it with a shell

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/practice"
lcpy list >all.txt
head -5 all.txt
listed=$(grep -c '^│ *[0-9]' all.txt)
packaged=$(ls "$RUN/src/src/leetcode_py/cli/resources/leetcode/json/problems" | wc -l)
echo "all: $listed listed, $((packaged)) in the package"
test "$listed" -gt 0
test "$listed" -eq "$packaged"
for t in grind-75 grind blind-75 neetcode-150 neetcode-250 neetcode algo-master-75; do
    count=$(lcpy list -t "$t" | grep -c '^│ *[0-9]')
    echo "$t $count"
    test "$count" -gt 0
done
lcpy list -t blind-75 -d Hard | tee hard.txt
rows=$(grep -c '^│ *[0-9]' hard.txt)
hard=$(grep -c '^│ *[0-9].*│ Hard ' hard.txt)
test "$hard" -gt 0
test "$hard" -eq "$rows"
if lcpy list -t no-such-tag; then echo "accepted a bad tag" >&2; exit 1; fi
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
if lcpy list -d NoSuchDifficulty; then exit 1; fi
```

Pass: both blocks exit 0, `grind-75`, `blind-75` and `algo-master-75` count 75, `neetcode-150` counts 150 and `neetcode-250` counts 250.

## Gotchas

- Known defects, to report as failed until their fix lands: `neetcode-250` counts 251, since `tags.json5` lists `remove_duplicates_from_sorted_array` twice under it, and an unknown difficulty prints an empty table and exits 0, so the second block fails.
- A narrow terminal wraps a row over several lines, so count rows by the number column. `env.sh` sets `COLUMNS=200`.
