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
from helpers import assert_target_indices, run_target_indices
from solution import Solution

# %%
# Example test case
nums = [1, 2, 5, 2, 3]
target = 2
expected = [1, 2]

# %%
result = run_target_indices(Solution, nums, target)
result

# %%
assert_target_indices(result, expected)
