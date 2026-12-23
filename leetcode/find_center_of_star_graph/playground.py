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
from helpers import assert_find_center, run_find_center
from solution import Solution

# %%
# Example test case
edges = [[1, 2], [2, 3], [4, 2]]
expected = 2

# %%
result = run_find_center(Solution, edges)
result

# %%
assert_find_center(result, expected)
