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
from helpers import assert_get_xor_sum, run_get_xor_sum
from solution import Solution

# %%
# Example test case
arr1 = [1, 2, 3]
arr2 = [6, 5]
expected = 0

# %%
result = run_get_xor_sum(Solution, arr1, arr2)
result

# %%
assert_get_xor_sum(result, expected)
