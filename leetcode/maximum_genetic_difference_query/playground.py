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
from helpers import assert_max_genetic_difference, run_max_genetic_difference
from solution import Solution

# %%
# Example test case
parents = [-1, 0, 1, 1]
queries = [[0, 2], [3, 2], [2, 5]]
expected = [2, 3, 7]

# %%
result = run_max_genetic_difference(Solution, parents, queries)
result

# %%
assert_max_genetic_difference(result, expected)
