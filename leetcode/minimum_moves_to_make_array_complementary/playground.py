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
nums = [1, 2, 4, 3]
limit = 4
expected = 1

# %%
result = run_min_moves(Solution, nums, limit)
result

# %%
assert_min_moves(result, expected)
