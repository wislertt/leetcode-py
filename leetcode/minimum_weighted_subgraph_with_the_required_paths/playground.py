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
from helpers import assert_minimum_weight, run_minimum_weight
from solution import Solution

# %%
# Example test case
n = 6
edges = [
    [0, 2, 2],
    [0, 5, 6],
    [1, 0, 3],
    [1, 4, 5],
    [2, 1, 1],
    [2, 3, 3],
    [2, 3, 4],
    [3, 4, 2],
    [4, 5, 1],
]
src1 = 0
src2 = 1
dest = 5
expected = 9

# %%
result = run_minimum_weight(Solution, n, edges, src1, src2, dest)
result

# %%
assert_minimum_weight(result, expected)
