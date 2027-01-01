# bake problem commands

## Sub-features

- `p-gen`, `p-test`, `p-del`, `nb-to-py`, `check-test-cases`.
- `gen-all-problems`, declined at its prompt.
- `check-consistency` without `--backup`.

## How to get to it (user POV)

`bake <command>` in a clone of the repo, as a contributor who adds or fixes a problem.

## Driving it with a shell

These commands rewrite `leetcode/`, so run them only in `$RUN/src`.

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/src"
b() { uv run --frozen bake "$@"; }
git status --short leetcode
b p-test -p two_sum
b p-del -p two_sum
test ! -e leetcode/two_sum
b p-gen -p two_sum
test -f leetcode/two_sum/playground.ipynb
if b p-gen -p two_sum; then echo "overwrote without --force" >&2; exit 1; fi
b p-gen -p two_sum --force
if b p-test -p two_sum; then echo "the stub passes" >&2; exit 1; fi
b nb-to-py
oxfmt leetcode/two_sum/README.md
b lint --no-tiers --include oxfmt --include ruff-format --include ruff-check
git diff --stat leetcode
git diff --exit-code --stat docs/site
git checkout -- leetcode
b p-test -p two_sum
if b p-test -p no_such_problem; then echo "accepted a bad name" >&2; exit 1; fi
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/src"
uv run --frozen bake check-test-cases
echo n | uv run --frozen bake gen-all-problems
git diff --exit-code --stat leetcode
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/src"
uv run --frozen bake check-consistency
git status --short leetcode
```

Pass: every block exits 0. In the first, `git status` prints nothing before the drive and `git diff` lists only `leetcode/two_sum/solution.py` after the format step, plus the `jupytext_version` line of `playground.py` when the installed jupytext is newer. The last block finds no drift and leaves `leetcode/` unchanged.

## Gotchas

- The format step of the first block leaves out the docs generators of a full `bake lint`, since they would copy the `two_sum` stub into `docs/site/`. It leaves `docs/site/` unchanged: `ignorePatterns` in `oxfmt.config.ts` skips the generated pages there.
- `p-gen` leaves `README.md` with other blank lines than the committed file. `oxfmt` removes the difference. Run it before `bake lint`, which fails when it has to format a file.
- The last block takes several minutes, since it generates and lints every problem.
- Inside `$RUN/src`, `lcpy` runs from the checkout's code, not the wheel. `lcpy-gen.md` covers the wheel.
