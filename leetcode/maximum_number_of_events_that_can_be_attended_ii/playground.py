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
from helpers import assert_max_value, run_max_value
from solution import Solution

# %%
# Example test case
events = [[1, 2, 4], [3, 4, 3], [2, 3, 1]]
k = 2
expected = 7

# %%
result = run_max_value(Solution, events, k)
result

# %%
assert_max_value(result, expected)
