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
from helpers import assert_find_best_value, run_find_best_value
from solution import Solution

# %%
# Example test case
arr = [4, 9, 3]
target = 10
expected = 3

# %%
result = run_find_best_value(Solution, arr, target)
result

# %%
assert_find_best_value(result, expected)
