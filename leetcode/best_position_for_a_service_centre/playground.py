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
from helpers import assert_get_min_dist_sum, run_get_min_dist_sum
from solution import Solution

# %%
# Example test case
positions = [[0, 1], [1, 0], [1, 2], [2, 1]]
expected = 4.0

# %%
result = run_get_min_dist_sum(Solution, positions)
result

# %%
assert_get_min_dist_sum(result, expected)
