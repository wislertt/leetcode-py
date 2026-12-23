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
from helpers import assert_get_coprimes, run_get_coprimes
from solution import Solution

# %%
# Example test case
nums = [2, 3, 3, 2]
edges = [[0, 1], [1, 2], [1, 3]]
expected = [-1, 0, 0, 1]

# %%
result = run_get_coprimes(Solution, nums, edges)
result

# %%
assert_get_coprimes(result, expected)
