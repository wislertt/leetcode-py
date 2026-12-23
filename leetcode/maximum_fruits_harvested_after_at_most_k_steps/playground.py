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
from helpers import assert_max_total_fruits, run_max_total_fruits
from solution import Solution

# %%
# Example test case
fruits = [[2, 8], [6, 3], [8, 6]]
start_pos = 5
k = 4
expected = 9

# %%
result = run_max_total_fruits(Solution, fruits, start_pos, k)
result

# %%
assert_max_total_fruits(result, expected)
