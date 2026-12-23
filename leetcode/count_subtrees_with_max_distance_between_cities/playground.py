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
from helpers import assert_count_subgraphs_for_each_diameter, run_count_subgraphs_for_each_diameter
from solution import Solution

# %%
# Example test case
n = 4
edges = [[1, 2], [2, 3], [2, 4]]
expected = [3, 4, 0]

# %%
result = run_count_subgraphs_for_each_diameter(Solution, n, edges)
result

# %%
assert_count_subgraphs_for_each_diameter(result, expected)
