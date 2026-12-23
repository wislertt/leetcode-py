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
from helpers import assert_minimum_white_tiles, run_minimum_white_tiles
from solution import Solution

# %%
# Example test case
floor = "10110101"
num_carpets = 2
carpet_len = 2
expected = 2

# %%
result = run_minimum_white_tiles(Solution, floor, num_carpets, carpet_len)
result

# %%
assert_minimum_white_tiles(result, expected)
