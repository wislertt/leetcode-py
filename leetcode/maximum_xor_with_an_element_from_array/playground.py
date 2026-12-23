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
from helpers import assert_maximize_xor, run_maximize_xor
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2, 3, 4]
queries = [[3, 1], [1, 3], [5, 6]]
expected = [3, 3, 7]

# %%
result = run_maximize_xor(Solution, nums, queries)
result

# %%
assert_maximize_xor(result, expected)
