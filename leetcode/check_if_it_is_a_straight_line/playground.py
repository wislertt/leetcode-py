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
from helpers import assert_check_straight_line, run_check_straight_line
from solution import Solution

# %%
# Example test case
coordinates = [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]]
expected = True

# %%
result = run_check_straight_line(Solution, coordinates)
result

# %%
assert_check_straight_line(result, expected)
