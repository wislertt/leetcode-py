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
from helpers import assert_distance_limited_paths_exist, run_distance_limited_paths_exist
from solution import Solution

# %%
# Example test case
n = 3
edge_list = [[0, 1, 2], [1, 2, 4], [2, 0, 8], [1, 0, 16]]
queries = [[0, 1, 2], [0, 2, 5]]
expected = [False, True]

# %%
result = run_distance_limited_paths_exist(Solution, n, edge_list, queries)
result

# %%
assert_distance_limited_paths_exist(result, expected)
