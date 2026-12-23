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
from helpers import assert_element_in_nums, run_element_in_nums
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2]
queries = [[0, 2], [2, 0], [3, 2], [5, 0]]
expected = [2, 2, -1, 0]

# %%
result = run_element_in_nums(Solution, nums, queries)
result

# %%
assert_element_in_nums(result, expected)
