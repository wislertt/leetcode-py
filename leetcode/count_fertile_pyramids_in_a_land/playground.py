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
from helpers import assert_count_pyramids, run_count_pyramids
from solution import Solution

# %%
# Example test case
grid = [[0, 1, 1, 0], [1, 1, 1, 1]]
expected = 2

# %%
result = run_count_pyramids(Solution, grid)
result

# %%
assert_count_pyramids(result, expected)
