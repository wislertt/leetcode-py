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
from helpers import assert_min_pair_sum, run_min_pair_sum
from solution import Solution

# %%
# Example test case
nums = [3, 5, 2, 3]
expected = 7

# %%
result = run_min_pair_sum(Solution, nums)
result

# %%
assert_min_pair_sum(result, expected)
