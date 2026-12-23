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
from helpers import assert_shortest_distance_color, run_shortest_distance_color
from solution import Solution

# %%
# Example test case
colors = [1, 1, 2, 1, 3, 2, 2, 3, 3]
queries = [[1, 3], [2, 2], [6, 1]]
expected = [3, 0, 3]

# %%
result = run_shortest_distance_color(Solution, colors, queries)
result

# %%
assert_shortest_distance_color(result, expected)
