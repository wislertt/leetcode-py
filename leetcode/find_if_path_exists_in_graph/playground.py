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
from helpers import assert_valid_path, run_valid_path
from solution import Solution

# %%
# Example test case
n = 3
edges = [[0, 1], [1, 2], [2, 0]]
source = 0
destination = 2
expected = True

# %%
result = run_valid_path(Solution, n, edges, source, destination)
result

# %%
assert_valid_path(result, expected)
