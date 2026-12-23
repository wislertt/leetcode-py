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
from helpers import assert_min_wasted_space, run_min_wasted_space
from solution import Solution

# %%
# Example test case
packages = [2, 3, 5]
boxes = [[4, 8], [2, 8]]
expected = 6

# %%
result = run_min_wasted_space(Solution, packages, boxes)
result

# %%
assert_min_wasted_space(result, expected)
