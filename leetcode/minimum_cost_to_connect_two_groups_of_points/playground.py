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
from helpers import assert_connect_two_groups, run_connect_two_groups
from solution import Solution

# %%
# Example test case
cost = [[15, 96], [36, 2]]
expected = 17

# %%
result = run_connect_two_groups(Solution, cost)
result

# %%
assert_connect_two_groups(result, expected)
