# lcpy gen

## Sub-features

- `-n` and `-s`, each once or repeated; `-t`, with or without `-d`; `-o`; `--force`; `--no-check`.
- An existing problem, and an unknown number, slug or tag.

## How to get to it (user POV)

`lcpy gen <options>` in any folder. Without `-o`, the problem folder lands in the current folder.

## Driving it with a shell

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
rm -rf "$RUN/practice/gen"
mkdir "$RUN/practice/gen"
cd "$RUN/practice/gen"
lcpy gen -n 1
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
lcpy gen -t neetcode-250 --no-check -o nc250
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
mkdir -p "$RUN/practice/gen"
cd "$RUN/practice/gen"
if lcpy gen -t grind-75 -d NoSuchDifficulty -o bad; then exit 1; fi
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

- Known defects: the last three blocks fail. Report each as failed until its fix lands, then drop its line here.
    - `-t neetcode-250` ends with `250 successful, 1 failed` and exit 1: `tags.json5` lists `remove_duplicates_from_sorted_array` twice under that tag.
    - An unknown difficulty generates nothing and exits 0.
    - After a `pip install`, a new problem folder holds a `__pycache__`: `pip` compiles the template's `__init__.py`, and `lcpy gen` copies the result. `uv` does not compile, so it does not show there.
- Without `--no-check`, each run ends with a ruff and ty pass. ty may report imports it cannot resolve; the exit code stays 0.
