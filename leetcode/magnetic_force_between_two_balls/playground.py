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
from helpers import assert_max_distance, run_max_distance
from solution import Solution

# %%
# Example test case
position = [1, 2, 3, 4, 7]
m = 3
expected = 3

# %%
result = run_max_distance(Solution, position, m)
result

# %%
assert_max_distance(result, expected)
