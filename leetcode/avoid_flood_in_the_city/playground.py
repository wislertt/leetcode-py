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
from helpers import assert_avoid_flood, run_avoid_flood
from solution import Solution

# %%
# Example test case
rains = [1, 2, 0, 0, 2, 1]
expected = [-1, -1, 2, 1, -1, -1]

# %%
result = run_avoid_flood(Solution, rains)
result

# %%
assert_avoid_flood(result, expected, rains)
