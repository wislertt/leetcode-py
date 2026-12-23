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
from helpers import assert_mct_from_leaf_values, run_mct_from_leaf_values
from solution import Solution

# %%
# Example test case
arr = [6, 2, 4]
expected = 32

# %%
result = run_mct_from_leaf_values(Solution, arr)
result

# %%
assert_mct_from_leaf_values(result, expected)
