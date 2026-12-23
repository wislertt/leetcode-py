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
from helpers import assert_min_difference, run_min_difference
from solution import Solution

# %%
# Example test case
nums = [1, 3, 4, 8]
queries = [[0, 1], [1, 2], [2, 3], [0, 3]]
expected = [2, 1, 4, 1]

# %%
result = run_min_difference(Solution, nums, queries)
result

# %%
assert_min_difference(result, expected)
