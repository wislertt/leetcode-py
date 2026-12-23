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
from helpers import assert_check_overlap, run_check_overlap
from solution import Solution

# %%
# Example test case
radius = 1
x_center = 0
y_center = 0
x1 = 1
y1 = -1
x2 = 3
y2 = 1
expected = True

# %%
result = run_check_overlap(Solution, radius, x_center, y_center, x1, y1, x2, y2)
result

# %%
assert_check_overlap(result, expected)
