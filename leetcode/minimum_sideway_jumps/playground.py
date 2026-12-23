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
from helpers import assert_min_side_jumps, run_min_side_jumps
from solution import Solution

# %%
# Example test case
obstacles = [0, 1, 2, 3, 0]
expected = 2

# %%
result = run_min_side_jumps(Solution, obstacles)
result

# %%
assert_min_side_jumps(result, expected)
