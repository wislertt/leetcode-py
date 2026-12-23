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
from helpers import assert_make_array_increasing, run_make_array_increasing
from solution import Solution

# %%
# Example test case
arr1 = [1, 5, 3, 6, 7]
arr2 = [1, 3, 2, 4]
expected = 1

# %%
result = run_make_array_increasing(Solution, arr1, arr2)
result

# %%
assert_make_array_increasing(result, expected)
