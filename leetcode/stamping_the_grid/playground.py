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
from helpers import assert_possible_to_stamp, run_possible_to_stamp
from solution import Solution

# %%
# Example test case
grid = [[1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]]
stamp_height = 4
stamp_width = 3
expected = True

# %%
result = run_possible_to_stamp(Solution, grid, stamp_height, stamp_width)
result

# %%
assert_possible_to_stamp(result, expected)
