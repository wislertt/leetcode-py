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
from helpers import assert_max_candies, run_max_candies
from solution import Solution

# %%
# Example test case
status = [1, 0, 1, 0]
candies = [7, 5, 4, 100]
keys: list[list[int]] = [[], [], [1], []]
contained_boxes: list[list[int]] = [[1, 2], [3], [], []]
initial_boxes = [0]
expected = 16

# %%
result = run_max_candies(Solution, status, candies, keys, contained_boxes, initial_boxes)
result

# %%
assert_max_candies(result, expected)
