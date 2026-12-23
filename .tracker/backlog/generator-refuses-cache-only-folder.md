# Let the generator write into a folder that holds only `__pycache__`

Status: needs-triage

`check_problem_exists` in `src/leetcode_py/tools/generator.py` counts any `leetcode/<name>/` folder as the problem. A branch switch leaves folders with nothing but an ignored `__pycache__`, and `bake p-gen` and `lcpy gen` refuse those until the user adds `--force`. `batch.py spawn` clears such a folder for a batch.

- Decide first: this changes when `lcpy gen` refuses, so it needs the maintainer's word.
- Done when a folder with no file outside `__pycache__` counts as absent, and any other folder is still refused.
