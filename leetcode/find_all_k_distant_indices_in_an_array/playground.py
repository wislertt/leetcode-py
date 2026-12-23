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
from helpers import assert_find_k_distant_indices, run_find_k_distant_indices
from solution import Solution

# %%
# Example test case
nums = [3, 4, 9, 1, 3, 9, 5]
key = 9
k = 1
expected = [1, 2, 3, 4, 5, 6]

# %%
result = run_find_k_distant_indices(Solution, nums, key, k)
result

# %%
assert_find_k_distant_indices(result, expected)
