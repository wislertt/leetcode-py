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
from helpers import assert_min_changes, run_min_changes
from solution import Solution

# %%
# Example test case
nums = [1, 2, 0, 3, 0]
k = 1
expected = 3

# %%
result = run_min_changes(Solution, nums, k)
result

# %%
assert_min_changes(result, expected)
