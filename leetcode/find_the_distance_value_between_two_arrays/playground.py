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
from helpers import assert_find_the_distance_value, run_find_the_distance_value
from solution import Solution

# %%
# Example test case
arr1 = [4, 5, 8]
arr2 = [10, 9, 1, 8]
d = 2
expected = 2

# %%
result = run_find_the_distance_value(Solution, arr1, arr2, d)
result

# %%
assert_find_the_distance_value(result, expected)
