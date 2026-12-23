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
from helpers import assert_minimum_abs_difference, run_minimum_abs_difference
from solution import Solution

# %%
# Example test case
arr = [4, 2, 1, 3]
expected = [[1, 2], [2, 3], [3, 4]]

# %%
result = run_minimum_abs_difference(Solution, arr)
result

# %%
assert_minimum_abs_difference(result, expected)
