# Make the generator report a ruff or ty failure

Status: needs-triage

`batch_format_and_check` in `src/leetcode_py/tools/generator.py` runs ruff and ty up to twice and never reports a failure that is left. So `bake p-gen` and `lcpy gen` end with exit code 0 for a problem whose Python does not parse. `batch.py regenerate` checks this itself.

- Decide first: a non-zero exit changes what users of `lcpy gen` see, so it needs the maintainer's word.
- `bake check-consistency` calls the same function on the whole tree and runs its own lint after it, so it must not stop earlier than it does now.
- When it is done, remove the check of its own that `_build` in `scripts/problem_creation/batch.py` makes.
