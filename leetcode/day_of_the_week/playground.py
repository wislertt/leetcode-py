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
from helpers import assert_day_of_the_week, run_day_of_the_week
from solution import Solution

# %%
# Example test case
day = 31
month = 8
year = 2019
expected = "Saturday"

# %%
result = run_day_of_the_week(Solution, day, month, year)
result

# %%
assert_day_of_the_week(result, expected)
