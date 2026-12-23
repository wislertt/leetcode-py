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
from helpers import assert_get_last_moment, run_get_last_moment
from solution import Solution

# %%
# Example test case
n = 4
left = [4, 3]
right = [0, 1]
expected = 4

# %%
result = run_get_last_moment(Solution, n, left, right)
result

# %%
assert_get_last_moment(result, expected)
