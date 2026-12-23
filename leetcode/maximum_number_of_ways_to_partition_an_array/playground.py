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
from helpers import assert_ways_to_partition, run_ways_to_partition
from solution import Solution

# %%
# Example test case
nums = [2, -1, 2]
k = 3
expected = 1

# %%
result = run_ways_to_partition(Solution, nums, k)
result

# %%
assert_ways_to_partition(result, expected)
