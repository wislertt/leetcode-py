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
from helpers import assert_create_sorted_array, run_create_sorted_array
from solution import Solution

# %%
# Example test case
instructions = [1, 5, 6, 2]
expected = 1

# %%
result = run_create_sorted_array(Solution, instructions)
result

# %%
assert_create_sorted_array(result, expected)
