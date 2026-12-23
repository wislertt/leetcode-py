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
from helpers import assert_kth_smallest, run_kth_smallest
from solution import Solution

# %%
# Example test case
mat = [[1, 3, 11], [2, 4, 6]]
k = 5
expected = 7

# %%
result = run_kth_smallest(Solution, mat, k)
result

# %%
assert_kth_smallest(result, expected)
