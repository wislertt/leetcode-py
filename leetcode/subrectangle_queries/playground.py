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
from helpers import assert_subrectangle_queries, run_subrectangle_queries
from solution import SubrectangleQueries

# %%
# Example test case
operations = [
    "SubrectangleQueries",
    "get_value",
    "update_subrectangle",
    "get_value",
    "get_value",
    "update_subrectangle",
    "get_value",
]
inputs = [
    [[[1, 1, 1], [2, 2, 2], [3, 3, 3]]],
    [0, 0],
    [0, 0, 2, 2, 100],
    [0, 0],
    [2, 2],
    [1, 1, 2, 2, 20],
    [2, 2],
]
expected = [None, 1, None, 100, 100, None, 20]

# %%
result, queries = run_subrectangle_queries(SubrectangleQueries, operations, inputs)
print(result)
queries

# %%
assert_subrectangle_queries(result, expected)
