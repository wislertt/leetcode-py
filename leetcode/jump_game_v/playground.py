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
from helpers import assert_max_jumps, run_max_jumps
from solution import Solution

# %%
# Example test case
arr = [6, 4, 14, 6, 8, 13, 9, 7, 10, 6, 12]
d = 2
expected = 4

# %%
result = run_max_jumps(Solution, arr, d)
result

# %%
assert_max_jumps(result, expected)
