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
from helpers import assert_watering_plants, run_watering_plants
from solution import Solution

# %%
# Example test case
plants = [2, 2, 3, 3]
capacity = 5
expected = 14

# %%
result = run_watering_plants(Solution, plants, capacity)
result

# %%
assert_watering_plants(result, expected)
