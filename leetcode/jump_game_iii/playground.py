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
from helpers import assert_can_reach, run_can_reach
from solution import Solution

# %%
# Example test case
arr = [4, 2, 3, 0, 3, 1, 2]
start = 5
expected = True

# %%
result = run_can_reach(Solution, arr, start)
result

# %%
assert_can_reach(result, expected)
