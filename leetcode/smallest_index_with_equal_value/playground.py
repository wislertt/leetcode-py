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
from helpers import assert_smallest_equal, run_smallest_equal
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2]
expected = 0

# %%
result = run_smallest_equal(Solution, nums)
result

# %%
assert_smallest_equal(result, expected)
