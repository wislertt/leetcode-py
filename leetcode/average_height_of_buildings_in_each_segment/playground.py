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
from helpers import assert_average_height_of_buildings, run_average_height_of_buildings
from solution import Solution

# %%
# Example test case
buildings = [[1, 4, 2], [3, 9, 4]]
expected = [[1, 3, 2], [3, 4, 3], [4, 9, 4]]

# %%
result = run_average_height_of_buildings(Solution, buildings)
result

# %%
assert_average_height_of_buildings(result, expected)
