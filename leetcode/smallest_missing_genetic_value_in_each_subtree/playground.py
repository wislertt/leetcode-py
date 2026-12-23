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
from helpers import assert_smallest_missing_value_subtree, run_smallest_missing_value_subtree
from solution import Solution

# %%
# Example test case
parents = [-1, 0, 0, 2]
nums = [1, 2, 3, 4]
expected = [5, 1, 1, 1]

# %%
result = run_smallest_missing_value_subtree(Solution, parents, nums)
result

# %%
assert_smallest_missing_value_subtree(result, expected)
