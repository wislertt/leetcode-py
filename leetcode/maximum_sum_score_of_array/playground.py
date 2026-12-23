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
from helpers import assert_maximum_sum_score, run_maximum_sum_score
from solution import Solution

# %%
# Example test case
nums = [4, 3, -2, 5]
expected = 10

# %%
result = run_maximum_sum_score(Solution, nums)
result

# %%
assert_maximum_sum_score(result, expected)
