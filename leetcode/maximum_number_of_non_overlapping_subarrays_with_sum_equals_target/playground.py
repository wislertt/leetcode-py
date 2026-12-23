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
from helpers import assert_max_non_overlapping, run_max_non_overlapping
from solution import Solution

# %%
# Example test case
nums = [1, 1, 1, 1, 1]
target = 2
expected = 2

# %%
result = run_max_non_overlapping(Solution, nums, target)
result

# %%
assert_max_non_overlapping(result, expected)
