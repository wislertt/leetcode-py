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
from helpers import assert_square_is_white, run_square_is_white
from solution import Solution

# %%
# Example test case
coordinates = "a1"
expected = False

# %%
result = run_square_is_white(Solution, coordinates)
result

# %%
assert_square_is_white(result, expected)
