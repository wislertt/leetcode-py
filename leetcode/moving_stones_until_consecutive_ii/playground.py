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
from helpers import assert_num_moves_stones_ii, run_num_moves_stones_ii
from solution import Solution

# %%
# Example test case
stones = [7, 4, 9]
expected = [1, 2]

# %%
result = run_num_moves_stones_ii(Solution, stones)
result

# %%
assert_num_moves_stones_ii(result, expected)
