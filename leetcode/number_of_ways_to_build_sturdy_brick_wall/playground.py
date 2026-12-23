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
from helpers import assert_build_wall, run_build_wall
from solution import Solution

# %%
# Example test case
height = 2
width = 3
bricks = [1, 2]
expected = 2

# %%
result = run_build_wall(Solution, height, width, bricks)
result

# %%
assert_build_wall(result, expected)
