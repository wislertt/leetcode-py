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
from helpers import assert_k_increasing, run_k_increasing
from solution import Solution

# %%
# Example test case
arr = [4, 1, 5, 2, 6, 2]
k = 3
expected = 2

# %%
result = run_k_increasing(Solution, arr, k)
result

# %%
assert_k_increasing(result, expected)
