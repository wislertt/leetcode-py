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
from helpers import assert_minimum_boxes, run_minimum_boxes
from solution import Solution

# %%
# Example test case
n = 10
expected = 6

# %%
result = run_minimum_boxes(Solution, n)
result

# %%
assert_minimum_boxes(result, expected)
