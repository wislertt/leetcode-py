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
from helpers import assert_max_area, run_max_area
from solution import Solution

# %%
# Example test case
h = 5
w = 4
horizontal_cuts = [1, 2, 4]
vertical_cuts = [1, 3]
expected = 4

# %%
result = run_max_area(Solution, h, w, horizontal_cuts, vertical_cuts)
result

# %%
assert_max_area(result, expected)
