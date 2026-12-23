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
from helpers import assert_max_average_ratio, run_max_average_ratio
from solution import Solution

# %%
# Example test case
classes = [[1, 2], [3, 5], [2, 2]]
extra_students = 2
expected = 0.78333

# %%
result = run_max_average_ratio(Solution, classes, extra_students)
result

# %%
assert_max_average_ratio(result, expected)
