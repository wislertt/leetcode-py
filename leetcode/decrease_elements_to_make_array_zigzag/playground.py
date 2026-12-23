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
from helpers import assert_moves_to_make_zigzag, run_moves_to_make_zigzag
from solution import Solution

# %%
# Example test case
nums = [9, 6, 1, 6, 2]
expected = 4

# %%
result = run_moves_to_make_zigzag(Solution, nums)
result

# %%
assert_moves_to_make_zigzag(result, expected)
