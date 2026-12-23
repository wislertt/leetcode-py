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
from helpers import assert_maximum_sum, run_maximum_sum
from solution import Solution

# %%
# Example test case
arr = [1, -2, 0, 3]
expected = 4

# %%
result = run_maximum_sum(Solution, arr)
result

# %%
assert_maximum_sum(result, expected)
