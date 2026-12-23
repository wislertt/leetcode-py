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
from helpers import assert_maximum_score, run_maximum_score
from solution import Solution

# %%
# Example test case
scores = [5, 2, 9, 8, 4]
edges = [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3], [2, 4]]
expected = 24

# %%
result = run_maximum_score(Solution, scores, edges)
result

# %%
assert_maximum_score(result, expected)
