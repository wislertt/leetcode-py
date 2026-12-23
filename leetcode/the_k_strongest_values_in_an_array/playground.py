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
from helpers import assert_get_strongest, run_get_strongest
from solution import Solution

# %%
# Example test case
arr = [1, 2, 3, 4, 5]
k = 2
expected = [5, 1]

# %%
result = run_get_strongest(Solution, arr, k)
result

# %%
assert_get_strongest(result, expected)
