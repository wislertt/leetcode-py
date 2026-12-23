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
from helpers import assert_number_ways, run_number_ways
from solution import Solution

# %%
# Example test case
hats = [[3, 4], [4, 5], [5]]
expected = 1

# %%
result = run_number_ways(Solution, hats)
result

# %%
assert_number_ways(result, expected)
