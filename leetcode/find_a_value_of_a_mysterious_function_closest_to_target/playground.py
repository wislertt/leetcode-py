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
from helpers import assert_closest_to_target, run_closest_to_target
from solution import Solution

# %%
# Example test case
arr = [9, 12, 3, 7, 15]
target = 5
expected = 2

# %%
result = run_closest_to_target(Solution, arr, target)
result

# %%
assert_closest_to_target(result, expected)
