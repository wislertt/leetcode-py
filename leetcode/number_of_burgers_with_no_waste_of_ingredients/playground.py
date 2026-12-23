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
from helpers import assert_num_of_burgers, run_num_of_burgers
from solution import Solution

# %%
# Example test case
tomato_slices = 16
cheese_slices = 7
expected = [1, 6]

# %%
result = run_num_of_burgers(Solution, tomato_slices, cheese_slices)
result

# %%
assert_num_of_burgers(result, expected)
