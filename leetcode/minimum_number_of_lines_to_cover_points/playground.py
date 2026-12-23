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
from helpers import assert_minimum_lines, run_minimum_lines
from solution import Solution

# %%
# Example test case
points = [[0, 1], [2, 3], [4, 5], [4, 3]]
expected = 2

# %%
result = run_minimum_lines(Solution, points)
result

# %%
assert_minimum_lines(result, expected)
