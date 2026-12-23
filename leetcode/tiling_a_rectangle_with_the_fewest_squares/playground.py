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
from helpers import assert_tiling_rectangle, run_tiling_rectangle
from solution import Solution

# %%
# Example test case
n = 2
m = 3
expected = 3

# %%
result = run_tiling_rectangle(Solution, n, m)
result

# %%
assert_tiling_rectangle(result, expected)
