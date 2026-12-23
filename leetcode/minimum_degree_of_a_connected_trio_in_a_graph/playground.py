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
from helpers import assert_min_trio_degree, run_min_trio_degree
from solution import Solution

# %%
# Example test case
n = 6
edges = [[1, 2], [1, 3], [3, 2], [4, 1], [5, 2], [3, 6]]
expected = 3

# %%
result = run_min_trio_degree(Solution, n, edges)
result

# %%
assert_min_trio_degree(result, expected)
