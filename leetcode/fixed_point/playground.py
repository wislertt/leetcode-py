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
from helpers import assert_fixed_point, run_fixed_point
from solution import Solution

# %%
# Example test case
arr = [-10, -5, 0, 3, 7]
expected = 3

# %%
result = run_fixed_point(Solution, arr)
result

# %%
assert_fixed_point(result, expected)
