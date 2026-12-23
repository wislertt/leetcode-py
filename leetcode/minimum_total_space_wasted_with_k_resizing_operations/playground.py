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
from helpers import assert_min_space_wasted_k_resizing, run_min_space_wasted_k_resizing
from solution import Solution

# %%
# Example test case
nums = [10, 20, 15, 30, 20]
k = 2
expected = 15

# %%
result = run_min_space_wasted_k_resizing(Solution, nums, k)
result

# %%
assert_min_space_wasted_k_resizing(result, expected)
