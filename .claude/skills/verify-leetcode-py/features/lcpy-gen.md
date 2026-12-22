# lcpy gen

## Sub-features

- `-n` and `-s`, each once or repeated; `-t`, with or without `-d`; `-o`; `--force`; `--no-check`.
- An existing problem, and an unknown number, slug, tag or difficulty.

## How to get to it (user POV)

`lcpy gen <options>` in any folder. Without `-o`, the problem folder lands in the current folder.

## Driving it with a shell

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
rm -rf "$RUN/practice/gen"
mkdir "$RUN/practice/gen"
cd "$RUN/practice/gen"
lcpy gen -n 1 2>&1 | tee gen.txt
if grep -i warning gen.txt; then echo "the ruff and ty pass warns" >&2; exit 1; fi
ls -A two_sum
lcpy gen -n 125 -n 206 -o many
lcpy gen -s invert_binary_tree -s clone_graph -o many
ls many
test "$(ls many | wc -l)" -eq 4
echo "# mine" >>two_sum/solution.py
if lcpy gen -n 1; then echo "overwrote without --force" >&2; exit 1; fi
grep -q "# mine" two_sum/solution.py
lcpy gen -n 1 --force
if grep -q "# mine" two_sum/solution.py; then echo "--force kept the old file" >&2; exit 1; fi
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
mkdir -p "$RUN/practice/gen"
cd "$RUN/practice/gen"
rm -rf tag
lcpy gen -t grind-75 -d Easy --no-check -o tag | tee tag.txt
made=$(ls tag | wc -l)
test "$made" -gt 0
grep "^Completed: $((made)) successful, 0 failed" tag.txt
for bad in "-n 999999" "-s no_such_problem" "-t no-such-tag" "-n 1 -s two_sum" ""; do
    if lcpy gen $bad -o bad; then echo "accepted: $bad" >&2; exit 1; fi
done
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
mkdir -p "$RUN/practice/gen"
cd "$RUN/practice/gen"
rm -rf nc250
lcpy gen -t neetcode-250 --no-check -o nc250 >nc250.txt
tail -1 nc250.txt
grep -q "^Completed: 250 successful, 0 failed" nc250.txt
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
mkdir -p "$RUN/practice/gen"
cd "$RUN/practice/gen"
if lcpy gen -t grind-75 -d NoSuchDifficulty -o bad 2>error.txt; then echo "accepted a bad difficulty" >&2; exit 1; fi
grep "^Error: Unknown difficulty 'NoSuchDifficulty'" error.txt
test ! -e bad
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
rm -rf "$RUN/practice/fresh"
lcpy gen -n 1 --no-check -o "$RUN/practice/fresh"
test ! -e "$RUN/practice/fresh/two_sum/__pycache__"
```

Pass: every block exits 0.

- `two_sum` holds `README.md`, `__init__.py`, `helpers.py`, `playground.ipynb`, `solution.py` and `test_solution.py`.
- The tag run makes at least one problem folder, and ends with `0 failed` and as many successes as folders.
- Each refused call prints an `Error:` or `Warning:` line that names the cause.

## Gotchas

- The `__pycache__` check needs the `pip` install that `prepare` makes: `pip` compiles the template's `__init__.py`, and `uv` does not.
- Without `--no-check`, each run ends with a ruff and ty pass. The exit code stays 0 when that pass finds something, so read its output.
