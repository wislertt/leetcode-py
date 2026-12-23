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
from helpers import assert_count_quadruplets, run_count_quadruplets
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 6]
expected = 1

# %%
result = run_count_quadruplets(Solution, nums)
result

# %%
assert_count_quadruplets(result, expected)
