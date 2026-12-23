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
from helpers import assert_kth_largest_value, run_kth_largest_value
from solution import Solution

# %%
# Example test case
matrix = [[5, 2], [1, 6]]
k = 1
expected = 7

# %%
result = run_kth_largest_value(Solution, matrix, k)
result

# %%
assert_kth_largest_value(result, expected)
