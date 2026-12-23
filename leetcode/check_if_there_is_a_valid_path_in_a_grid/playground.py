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
from helpers import assert_has_valid_path, run_has_valid_path
from solution import Solution

# %%
# Example test case
grid = [[2, 4, 3], [6, 5, 2]]
expected = True

# %%
result = run_has_valid_path(Solution, grid)
result

# %%
assert_has_valid_path(result, expected)
