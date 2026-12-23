---
name: verify-leetcode-py
description: "Verify leetcode-py before it is released, the way a user meets it. Builds the wheel from the checkout, installs it in a clean virtual environment, runs the package tests against it, then drives the lcpy commands, a generated problem with its notebook, the data structures and the problem bake commands. Use before a leetcode-py PR is called ready (touched features) and before the merge to main that releases (every feature)."
---

# Verify leetcode-py before a release

The unit is the `leetcode-py-sdk` wheel: the `lcpy` command, the `leetcode_py` library and the problem templates inside it. Contributors also use the `bake` commands of the repo. This skill drives a build of the checkout and publishes nothing. Read `features/README.md` before driving.

## Artifact

Pick a run folder outside the checkout and build into it, from the root of the checkout:

```sh
.agents/skills/verify-leetcode-py/scripts/prepare <run-folder>
```

- The run folder is new, empty, or one that `prepare` made from this checkout. `prepare` and `cleanup` refuse any other folder before they delete anything.
- Each `prepare` empties `$RUN/evidence`. Copy evidence you still need out of the run folder before you prepare it again.
- It clones the checkout with its uncommitted changes into `$RUN/src` and builds there, since `bake build` writes the version into its own tree. Never build or run a `bake` problem command in the user's checkout.
- The version is `99.0.0`, which PyPI does not have, so an install that falls back to PyPI fails.
- It installs the wheel with `pip`, plus `pytest` and `jupyter`, into a new Python 3.13 environment in `$RUN/venv`.
- It needs the tools of `bake setup-dev`: `uv`, `mise` and the Graphviz that `.mise.toml` pins.

## Launch

Start each drive in a fresh `bash` in the checkout. Every block loads the environment of the checkout's latest `prepare` through `verify-leetcode-py.sh`, a link in the checkout's git folder, so it needs no variable from an earlier call. The environment sets `RUN`, `WHEEL` and `SDIST`, and puts `$RUN/venv/bin` and Graphviz first on `PATH`. Practice in `$RUN/practice`. Nothing keeps running between drives. Two checkouts can each have a run at the same time. In one checkout, a new `prepare` replaces the run the blocks use.

## Doctor

Run before the first drive and after any failed one:

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/practice"
command -v lcpy
lcpy --version
dot -V
python -c 'import leetcode_py; print(leetcode_py.__file__)'
git -C "$RUN/src" remote
```

Pass only when `lcpy` is `$RUN/venv/bin/lcpy`, the version is `99.0.0`, `leetcode_py` loads from `$RUN/venv`, `dot` prints its version and no remote is listed. `0.0.0` means the checkout is being driven: stop.

## E2E first

The repo's end-to-end test, `tests/e2e/test_wheel.py`, builds the wheel, installs it on the oldest supported Python, then lists, generates and solves a problem. Run it first, in the checkout, with `uv run --frozen bake test-e2e`. Then run `features/package-tests.md`, which points the repo's tests at the installed wheel, then drive the sub-features marked `drive` in `features/README.md`. When a check you drive proves stable, move it into the repo's tests and mark it `tests`.

## Drive

Each feature file holds its recipe. Run its blocks in order, each in a fresh `bash` in the checkout, with the capture command under Evidence. A block passes when it exits 0 and the output matches what the file says.

## Evidence

Run each block with this capture command, with the feature's name in `feature`:

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
feature=lcpy-list
evidence=$RUN/evidence
cat >"$evidence/block.sh" <<'BLOCK'
<the block>
BLOCK
code=0
bash -v "$evidence/block.sh" </dev/null >>"$evidence/$feature.log" 2>&1 || code=$?
echo "exit $code" >>"$evidence/$feature.log"
cat "$evidence/$feature.log"
exit "$code"
```

- `$RUN/evidence/<feature>.log` then holds the commands, their output and the exit code of each block.
- Judge by the files written as well as the exit code and the output.
- Before cleanup, copy `$RUN/evidence/` to a folder of your own outside the checkout and the run folder. Keep it until the PR is merged, and commit none of it.
- Never run `env`, `printenv` or `set -x` in a sweep: they print token values.

## Cleanup

Check that the evidence copy exists, then remove the run folder. This block deletes `$RUN/evidence`, so in the capture command set `evidence` to the absolute path of the copy:

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
.agents/skills/verify-leetcode-py/scripts/cleanup "$RUN"
```

## PR evidence

End the run with one bullet for the PR body, in this form and nothing more; a rerun replaces it, and it names no local path and no token count:

`- **Verification sweep** (verify-leetcode-py, <model>, at <short sha>): <N of M areas pass>. <Defects found, and where each was fixed, or "none">. <Environment limits, or nothing>.`

## Helpers

- `scripts/prepare <run-folder>`: builds, installs and writes `env.sh`. Shown under Artifact.
- `scripts/cleanup <run-folder>`: deletes a run folder that `prepare` made from this checkout. Shown under Cleanup.

## Gates

- Touched features, before a PR is called ready: those that "Source paths" in `features/README.md` lists for the paths in `git diff --name-only main...HEAD`.
- The repo's tests, in CI on every PR (`ci.yml`) and again in CD after a merge (`cd.yml`):
    - Against the checkout: `test.yml` on Linux, `test-reproducibility.yml` on Linux, macOS and Windows, and the unit tests on macOS and Windows (`test-cross-platform`).
    - Against a built wheel: the end-to-end test on Linux, macOS and Windows (`test-cross-platform`).
    - Against LeetCode: `live-scrape`.
- GitHub makes no check pass before a merge to `main`: `gh api repos/wislertt/leetcode-py/rules/branches/main` lists no `required_status_checks` rule, and neither does `.github/settings.yml`. The maintainer waits for every check anyway, `semantic-pull-request` included. A passing `live-scrape` can carry a warning that LeetCode blocked us or could not be reached, so nothing was checked against LeetCode.
- Every feature, before each merge to `main`: `cd.yml` runs semantic-release there and publishes to PyPI.
- A feature's map entry is updated inside the PR that changes the feature.

## Wrong turns

When a step of this skill or its feature map led you wrong, write each case as a line in the session's debrief, as the repo's debrief doc says:

- A step or map entry that was wrong or stale when run: **Stale steering**, naming the file, even when you fixed it in the same PR.
- A wrong verdict, a pass on a broken feature or a fail on a working one, found by this session or a later one: the fact starts `wrong verdict:`, under **Stale steering** when the fix is in the skill or map and under **Automated checks** when it is in the e2e tests. A wrong verdict is a wrong result, so the retro routes it at once.
- A drive step you did by hand that a helper or an e2e test could do: **Repeated work**.
