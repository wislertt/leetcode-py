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
from helpers import assert_minimum_incompatibility, run_minimum_incompatibility
from solution import Solution

# %%
# Example test case
nums = [1, 2, 1, 4]
k = 2
expected = 4

# %%
result = run_minimum_incompatibility(Solution, nums, k)
result

# %%
assert_minimum_incompatibility(result, expected)
