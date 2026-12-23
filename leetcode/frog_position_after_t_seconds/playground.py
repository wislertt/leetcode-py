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
from helpers import assert_frog_position, run_frog_position
from solution import Solution

# %%
# Example test case
n = 7
edges = [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]]
t = 2
target = 4
expected = 0.16666666666666666

# %%
result = run_frog_position(Solution, n, edges, t, target)
result

# %%
assert_frog_position(result, expected)
