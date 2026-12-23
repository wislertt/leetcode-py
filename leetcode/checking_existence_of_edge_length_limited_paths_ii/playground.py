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
from helpers import assert_distance_limited_paths, run_distance_limited_paths
from solution import DistanceLimitedPathsExist

# %%
# Example test case
operations = ["DistanceLimitedPathsExist", "query", "query", "query", "query"]
inputs = [
    [6, [[0, 2, 4], [0, 3, 2], [1, 2, 3], [2, 3, 1], [4, 5, 5]]],
    [2, 3, 2],
    [1, 3, 3],
    [2, 0, 3],
    [0, 5, 6],
]
expected = [None, True, False, True, False]

# %%
result, paths = run_distance_limited_paths(DistanceLimitedPathsExist, operations, inputs)
print(result)
paths

# %%
assert_distance_limited_paths(result, expected)
