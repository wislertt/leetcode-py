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
from helpers import assert_box_delivering, run_box_delivering
from solution import Solution

# %%
# Example test case
boxes = [[1, 1], [2, 1], [1, 1]]
ports_count = 2
max_boxes = 3
max_weight = 3
expected = 4

# %%
result = run_box_delivering(Solution, boxes, ports_count, max_boxes, max_weight)
result

# %%
assert_box_delivering(result, expected)
