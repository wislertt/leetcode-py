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
from helpers import assert_count_hill_valley, run_count_hill_valley
from solution import Solution

# %%
# Example test case
nums = [2, 4, 1, 1, 6, 5]
expected = 3

# %%
result = run_count_hill_valley(Solution, nums)
result

# %%
assert_count_hill_valley(result, expected)
