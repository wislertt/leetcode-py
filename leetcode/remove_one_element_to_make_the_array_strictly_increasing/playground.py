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
from helpers import assert_can_be_increasing, run_can_be_increasing
from solution import Solution

# %%
# Example test case
nums = [1, 2, 10, 5, 7]
expected = True

# %%
result = run_can_be_increasing(Solution, nums)
result

# %%
assert_can_be_increasing(result, expected)
