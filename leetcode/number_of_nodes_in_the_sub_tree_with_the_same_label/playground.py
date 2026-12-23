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
from helpers import assert_count_sub_trees, run_count_sub_trees
from solution import Solution

# %%
# Example test case
n = 7
edges = [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]]
labels = "abaedcd"
expected = [2, 1, 1, 1, 1, 1, 1]

# %%
result = run_count_sub_trees(Solution, n, edges, labels)
result

# %%
assert_count_sub_trees(result, expected)
