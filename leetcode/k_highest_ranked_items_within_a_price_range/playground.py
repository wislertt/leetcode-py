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
from helpers import assert_highest_ranked_k_items, run_highest_ranked_k_items
from solution import Solution

# %%
# Example test case
grid = [[1, 2, 0, 1], [1, 3, 0, 1], [0, 2, 5, 1]]
pricing = [2, 5]
start = [0, 0]
k = 3
expected = [[0, 1], [1, 1], [2, 1]]

# %%
result = run_highest_ranked_k_items(Solution, grid, pricing, start, k)
result

# %%
assert_highest_ranked_k_items(result, expected)
