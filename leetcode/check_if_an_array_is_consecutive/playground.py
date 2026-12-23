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
from helpers import assert_is_consecutive, run_is_consecutive
from solution import Solution

# %%
# Example test case
nums = [1, 3, 4, 2]
expected = True

# %%
result = run_is_consecutive(Solution, nums)
result

# %%
assert_is_consecutive(result, expected)
