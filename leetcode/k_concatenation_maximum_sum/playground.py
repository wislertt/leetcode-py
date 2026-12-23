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
from helpers import assert_k_concatenation_max_sum, run_k_concatenation_max_sum
from solution import Solution

# %%
# Example test case
arr = [1, -2, 1]
k = 5
expected = 2

# %%
result = run_k_concatenation_max_sum(Solution, arr, k)
result

# %%
assert_k_concatenation_max_sum(result, expected)
