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
from helpers import assert_num_of_ways, run_num_of_ways
from solution import Solution

# %%
# Example test case
n = 1
expected = 12

# %%
result = run_num_of_ways(Solution, n)
result

# %%
assert_num_of_ways(result, expected)
