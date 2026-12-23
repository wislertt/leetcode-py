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
from helpers import assert_max_satisfaction, run_max_satisfaction
from solution import Solution

# %%
# Example test case
satisfaction = [-1, -8, 0, 5, -9]
expected = 14

# %%
result = run_max_satisfaction(Solution, satisfaction)
result

# %%
assert_max_satisfaction(result, expected)
