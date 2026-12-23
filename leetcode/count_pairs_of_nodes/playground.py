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
from helpers import assert_count_pairs, run_count_pairs
from solution import Solution

# %%
# Example test case
n = 4
edges = [[1, 2], [2, 4], [1, 3], [2, 3], [2, 1]]
queries = [2, 3]
expected = [6, 5]

# %%
result = run_count_pairs(Solution, n, edges, queries)
result

# %%
assert_count_pairs(result, expected)
