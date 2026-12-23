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
from helpers import assert_min_jumps, run_min_jumps
from solution import Solution

# %%
# Example test case
arr = [100, -23, -23, 404, 100, 23, 23, 23, 3, 404]
expected = 3

# %%
result = run_min_jumps(Solution, arr)
result

# %%
assert_min_jumps(result, expected)
