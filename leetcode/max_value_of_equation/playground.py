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
from helpers import assert_find_max_value_of_equation, run_find_max_value_of_equation
from solution import Solution

# %%
# Example test case
points = [[1, 3], [2, 0], [5, 10], [6, -10]]
k = 1
expected = 4

# %%
result = run_find_max_value_of_equation(Solution, points, k)
result

# %%
assert_find_max_value_of_equation(result, expected)
