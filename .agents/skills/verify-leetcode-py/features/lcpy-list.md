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
    case $t in
        grind-75 | blind-75 | algo-master-75) test "$count" -eq 75 ;;
        neetcode-150) test "$count" -eq 150 ;;
        neetcode-250) test "$count" -eq 250 ;;
        *) test "$count" -gt 0 ;;
    esac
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
cd "$RUN/practice"
if lcpy list -d NoSuchDifficulty 2>error.txt; then echo "accepted a bad difficulty" >&2; exit 1; fi
grep "^Error: Unknown difficulty 'NoSuchDifficulty'" error.txt
```

Pass: both blocks exit 0.

## Gotchas

- A narrow terminal wraps a row over several lines, so count rows by the number column. `env.sh` sets `COLUMNS=200`.
