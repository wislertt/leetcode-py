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
from helpers import assert_count_special_subsequences, run_count_special_subsequences
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2, 2]
expected = 3

# %%
result = run_count_special_subsequences(Solution, nums)
result

# %%
assert_count_special_subsequences(result, expected)
