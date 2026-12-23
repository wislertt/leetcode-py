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
from helpers import assert_min_moves, run_min_moves
from solution import Solution

# %%
# Example test case
target = 19
max_doubles = 2
expected = 7

# %%
result = run_min_moves(Solution, target, max_doubles)
result

# %%
assert_min_moves(result, expected)
