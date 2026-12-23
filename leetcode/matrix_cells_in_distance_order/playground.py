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
from helpers import assert_all_cells_dist_order, run_all_cells_dist_order
from solution import Solution

# %%
# Example test case
rows = 2
cols = 3
r_center = 1
c_center = 2
expected = [[1, 2], [0, 2], [1, 1], [0, 1], [1, 0], [0, 0]]

# %%
result = run_all_cells_dist_order(Solution, rows, cols, r_center, c_center)
result

# %%
assert_all_cells_dist_order(result, expected, r_center, c_center)
