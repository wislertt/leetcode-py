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
from helpers import assert_display_table, run_display_table
from solution import Solution

# %%
# Example test case
orders = [
    ["David", "3", "Ceviche"],
    ["Corina", "10", "Beef Burrito"],
    ["David", "3", "Fried Chicken"],
    ["Carla", "5", "Water"],
    ["Carla", "5", "Ceviche"],
    ["Rous", "3", "Ceviche"],
]
expected = [
    ["Table", "Beef Burrito", "Ceviche", "Fried Chicken", "Water"],
    ["3", "0", "2", "1", "0"],
    ["5", "0", "1", "0", "1"],
    ["10", "1", "0", "0", "0"],
]

# %%
result = run_display_table(Solution, orders)
result

# %%
assert_display_table(result, expected)
