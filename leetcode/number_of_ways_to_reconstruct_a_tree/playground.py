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
from helpers import assert_check_ways, run_check_ways
from solution import Solution

# %%
# Example test case
pairs = [[1, 2], [2, 3]]
expected = 1

# %%
result = run_check_ways(Solution, pairs)
result

# %%
assert_check_ways(result, expected)
