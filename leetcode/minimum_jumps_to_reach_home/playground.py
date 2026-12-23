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
from helpers import assert_minimum_jumps, run_minimum_jumps
from solution import Solution

# %%
# Example test case
forbidden = [14, 4, 18, 1, 15]
a = 3
b = 15
x = 9
expected = 3

# %%
result = run_minimum_jumps(Solution, forbidden, a, b, x)
result

# %%
assert_minimum_jumps(result, expected)
