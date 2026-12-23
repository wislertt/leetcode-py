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
from helpers import assert_maximum_units, run_maximum_units
from solution import Solution

# %%
# Example test case
box_types = [[1, 3], [2, 2], [3, 1]]
truck_size = 4
expected = 8

# %%
result = run_maximum_units(Solution, box_types, truck_size)
result

# %%
assert_maximum_units(result, expected)
