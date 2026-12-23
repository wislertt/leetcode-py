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
from helpers import assert_odd_cells, run_odd_cells
from solution import Solution

# %%
# Example test case
m = 2
n = 3
indices = [[0, 1], [1, 1]]
expected = 6

# %%
result = run_odd_cells(Solution, m, n, indices)
result

# %%
assert_odd_cells(result, expected)
