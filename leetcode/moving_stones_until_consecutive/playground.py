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
from helpers import assert_num_moves_stones, run_num_moves_stones
from solution import Solution

# %%
# Example test case
a = 1
b = 2
c = 5
expected = [1, 2]

# %%
result = run_num_moves_stones(Solution, a, b, c)
result

# %%
assert_num_moves_stones(result, expected)
