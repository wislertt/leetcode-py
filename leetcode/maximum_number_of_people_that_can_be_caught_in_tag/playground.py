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
from helpers import assert_catch_maximum_amountof_people, run_catch_maximum_amountof_people
from solution import Solution

# %%
# Example test case
team = [0, 1, 0, 1, 0]
dist = 3
expected = 2

# %%
result = run_catch_maximum_amountof_people(Solution, team, dist)
result

# %%
assert_catch_maximum_amountof_people(result, expected)
