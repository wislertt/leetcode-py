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
from helpers import assert_min_domino_rotations, run_min_domino_rotations
from solution import Solution

# %%
# Example test case
tops = [2, 1, 2, 4, 2, 2]
bottoms = [5, 2, 6, 2, 3, 2]
expected = 2

# %%
result = run_min_domino_rotations(Solution, tops, bottoms)
result

# %%
assert_min_domino_rotations(result, expected)
