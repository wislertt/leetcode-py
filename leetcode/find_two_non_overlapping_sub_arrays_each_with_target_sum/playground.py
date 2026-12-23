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
from helpers import assert_min_sum_of_lengths, run_min_sum_of_lengths
from solution import Solution

# %%
# Example test case
arr = [3, 2, 2, 4, 3]
target = 3
expected = 2

# %%
result = run_min_sum_of_lengths(Solution, arr, target)
result

# %%
assert_min_sum_of_lengths(result, expected)
