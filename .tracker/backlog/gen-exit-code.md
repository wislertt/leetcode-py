# `lcpy gen` exits 0 when ruff or ty still reports an error

Status: needs-triage

`batch_format_and_check` (`src/leetcode_py/tools/generator.py`), called from `src/leetcode_py/cli/commands/gen.py`, drops the result when ruff or ty still fails after the retry, so `lcpy gen` exits 0. It behaved so before the cross-platform checks work.

- Run the remaining batches, then exit 1.
- This changes a public command's exit code, so the maintainer decides.
