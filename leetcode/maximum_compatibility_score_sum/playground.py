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
from helpers import assert_max_compatibility_sum, run_max_compatibility_sum
from solution import Solution

# %%
# Example test case
students = [[1, 1, 0], [1, 0, 1], [0, 0, 1]]
mentors = [[1, 0, 0], [0, 0, 1], [1, 1, 0]]
expected = 8

# %%
result = run_max_compatibility_sum(Solution, students, mentors)
result

# %%
assert_max_compatibility_sum(result, expected)
