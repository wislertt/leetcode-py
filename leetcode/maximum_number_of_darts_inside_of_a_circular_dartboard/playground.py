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
from helpers import assert_num_points, run_num_points
from solution import Solution

# %%
# Example test case
darts = [[-2, 0], [2, 0], [0, 2], [0, -2]]
r = 2
expected = 4

# %%
result = run_num_points(Solution, darts, r)
result

# %%
assert_num_points(result, expected)
