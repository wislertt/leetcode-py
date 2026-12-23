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
from helpers import assert_find_latest_step, run_find_latest_step
from solution import Solution

# %%
# Example test case
arr = [3, 5, 1, 2, 4]
m = 1
expected = 4

# %%
result = run_find_latest_step(Solution, arr, m)
result

# %%
assert_find_latest_step(result, expected)
