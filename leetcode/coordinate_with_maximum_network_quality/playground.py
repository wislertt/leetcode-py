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
from helpers import assert_best_coordinate, run_best_coordinate
from solution import Solution

# %%
# Example test case
towers = [[1, 2, 5], [2, 1, 7], [3, 1, 9]]
radius = 2
expected = [2, 1]

# %%
result = run_best_coordinate(Solution, towers, radius)
result

# %%
assert_best_coordinate(result, expected)
