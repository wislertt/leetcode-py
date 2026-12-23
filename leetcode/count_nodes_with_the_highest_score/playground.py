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
from helpers import assert_count_highest_score_nodes, run_count_highest_score_nodes
from solution import Solution

# %%
# Example test case
parents = [-1, 2, 0, 2, 0]
expected = 3

# %%
result = run_count_highest_score_nodes(Solution, parents)
result

# %%
assert_count_highest_score_nodes(result, expected)
