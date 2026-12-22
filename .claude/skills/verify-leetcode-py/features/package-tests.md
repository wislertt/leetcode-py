# Package tests

## Sub-features

- The tests of the CLI, the data structures and the tools in `tests/`.
- The tests of every solved problem in `leetcode/`.

## How to get to it (user POV)

A user never runs these. They prove the installed wheel does what the checkout does, which CI does not check.

## Driving it with pytest

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
rm -rf "$RUN/suite"
mkdir "$RUN/suite"
cp -R "$RUN/src/tests" "$RUN/src/leetcode" "$RUN/suite/"
rm -rf "$RUN/suite/tests/repo"
cd "$RUN/suite"
python -m pytest -q -p no:cacheprovider tests
python -m pytest -q -p no:cacheprovider leetcode
```

Pass: both runs exit 0 with no failed test.

## Gotchas

- `tests/repo` checks the repo's own files, so it runs only in the checkout.
