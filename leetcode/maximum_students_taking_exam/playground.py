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
from helpers import assert_max_students, run_max_students
from solution import Solution

# %%
# Example test case
seats = [
    ["#", ".", "#", "#", ".", "#"],
    [".", "#", "#", "#", "#", "."],
    ["#", ".", "#", "#", ".", "#"],
]
expected = 4

# %%
result = run_max_students(Solution, seats)
result

# %%
assert_max_students(result, expected)
