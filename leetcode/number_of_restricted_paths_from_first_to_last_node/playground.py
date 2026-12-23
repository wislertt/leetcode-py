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
from helpers import assert_count_restricted_paths, run_count_restricted_paths
from solution import Solution

# %%
# Example test case
n = 5
edges = [[1, 2, 3], [1, 3, 3], [2, 3, 1], [1, 4, 2], [5, 2, 2], [3, 5, 1], [5, 4, 10]]
expected = 3

# %%
result = run_count_restricted_paths(Solution, n, edges)
result

# %%
assert_count_restricted_paths(result, expected)
