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
from helpers import assert_max_sum_range_query, run_max_sum_range_query
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4, 5]
requests = [[1, 3], [0, 1]]
expected = 19

# %%
result = run_max_sum_range_query(Solution, nums, requests)
result

# %%
assert_max_sum_range_query(result, expected)
