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
from helpers import assert_is_boomerang, run_is_boomerang
from solution import Solution

# %%
# Example test case
points = [[1, 1], [2, 3], [3, 2]]
expected = True

# %%
result = run_is_boomerang(Solution, points)
result

# %%
assert_is_boomerang(result, expected)
