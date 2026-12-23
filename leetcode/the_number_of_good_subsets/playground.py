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
from helpers import assert_number_of_good_subsets, run_number_of_good_subsets
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4]
expected = 6

# %%
result = run_number_of_good_subsets(Solution, nums)
result

# %%
assert_number_of_good_subsets(result, expected)
