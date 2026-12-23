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
from helpers import assert_find_kth_positive, run_find_kth_positive
from solution import Solution

# %%
# Example test case
arr = [2, 3, 4, 7, 11]
k = 5
expected = 9

# %%
result = run_find_kth_positive(Solution, arr, k)
result

# %%
assert_find_kth_positive(result, expected)
