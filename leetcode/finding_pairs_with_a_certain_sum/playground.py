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
from helpers import assert_find_sum_pairs, run_find_sum_pairs
from solution import FindSumPairs

# %%
# Example test case
operations = ["FindSumPairs", "count", "add", "count", "count", "add", "add", "count"]
inputs = [[[1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4]], [7], [3, 2], [8], [4], [0, 1], [1, 1], [7]]
expected = [None, 8, None, 2, 1, None, None, 11]

# %%
result, obj = run_find_sum_pairs(FindSumPairs, operations, inputs)
print(result)
obj

# %%
assert_find_sum_pairs(result, expected)
