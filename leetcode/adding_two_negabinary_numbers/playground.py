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
from helpers import assert_add_negabinary, run_add_negabinary
from solution import Solution

# %%
# Example test case
arr1 = [1, 1, 1, 1, 1]
arr2 = [1, 0, 1]
expected = [1, 0, 0, 0, 0]

# %%
result = run_add_negabinary(Solution, arr1, arr2)
result

# %%
assert_add_negabinary(result, expected)
