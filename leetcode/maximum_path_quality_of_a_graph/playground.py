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
from helpers import assert_maximal_path_quality, run_maximal_path_quality
from solution import Solution

# %%
# Example test case
values = [0, 32, 10, 43]
edges = [[0, 1, 10], [1, 2, 15], [0, 3, 10]]
max_time = 49
expected = 75

# %%
result = run_maximal_path_quality(Solution, values, edges, max_time)
result

# %%
assert_maximal_path_quality(result, expected)
