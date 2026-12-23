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
from helpers import assert_can_three_parts_equal_sum, run_can_three_parts_equal_sum
from solution import Solution

# %%
# Example test case
arr = [0, 2, 1, -6, 6, -7, 9, 1, 2, 0, 1]
expected = True

# %%
result = run_can_three_parts_equal_sum(Solution, arr)
result

# %%
assert_can_three_parts_equal_sum(result, expected)
