# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.8
#   kernelspec:
#     display_name: leetcode-py-py3.13
#     language: python
#     name: python3
# ---

# %%
from helpers import assert_delete_duplicate_folder, run_delete_duplicate_folder
from solution import Solution

# %%
# Example test case
paths = [["a"], ["c"], ["d"], ["a", "b"], ["c", "b"], ["d", "a"]]
expected = [["d"], ["d", "a"]]

# %%
result = run_delete_duplicate_folder(Solution, paths)
result

# %%
assert_delete_duplicate_folder(result, expected)
