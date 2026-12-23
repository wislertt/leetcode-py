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
from helpers import assert_color_the_grid, run_color_the_grid
from solution import Solution

# %%
# Example test case
m = 5
n = 5
expected = 580986

# %%
result = run_color_the_grid(Solution, m, n)
result

# %%
assert_color_the_grid(result, expected)
