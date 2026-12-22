# lcpy list

## Sub-features

- Every problem, by tag (`-t`), by difficulty (`-d`), and both.
- An unknown tag or difficulty.

## How to get to it (user POV)

`lcpy list`, to find a number or slug for `lcpy gen`.

## Driving it with a shell

```bash
. "$RUN/env.sh" && cd "$RUN/practice"
lcpy list >all.txt
head -5 all.txt
grep -c '^│ *[0-9]' all.txt
ls "$RUN/src/src/leetcode_py/cli/resources/leetcode/json/problems" | wc -l
for t in grind-75 grind blind-75 neetcode-150 neetcode-250 neetcode algo-master-75; do
    echo "$t $(lcpy list -t $t | grep -c '^│ *[0-9]')"
done
lcpy list -t blind-75 -d Hard
if lcpy list -t no-such-tag; then echo "accepted a bad tag" >&2; exit 1; fi
```

```bash
. "$RUN/env.sh"
if lcpy list -d NoSuchDifficulty; then exit 1; fi
```

Pass: both blocks exit 0, the first two counts are equal, `grind-75`, `blind-75` and `algo-master-75` count 75, `neetcode-150` 150 and `neetcode-250` 250, and the filtered table shows only `Hard`.

## Gotchas

- Known defects, to report as failed until their fix lands: `neetcode-250` counts 251, since `tags.json5` lists `remove_duplicates_from_sorted_array` twice under it, and an unknown difficulty prints an empty table and exits 0, so the second block fails.
- A narrow terminal wraps a row over several lines, so count rows by the number column. `env.sh` sets `COLUMNS=200`.
