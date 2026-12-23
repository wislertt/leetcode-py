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
from helpers import assert_count_different_subsequence_gcds, run_count_different_subsequence_gcds
from solution import Solution

# %%
# Example test case
nums = [6, 10, 3]
expected = 5

# %%
result = run_count_different_subsequence_gcds(Solution, nums)
result

# %%
assert_count_different_subsequence_gcds(result, expected)
