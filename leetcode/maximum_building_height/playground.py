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
from helpers import assert_max_building, run_max_building
from solution import Solution

# %%
# Example test case
n = 5
restrictions = [[2, 1], [4, 1]]
expected = 2

# %%
result = run_max_building(Solution, n, restrictions)
result

# %%
assert_max_building(result, expected)
