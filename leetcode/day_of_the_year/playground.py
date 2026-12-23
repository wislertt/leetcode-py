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
from helpers import assert_day_of_year, run_day_of_year
from solution import Solution

# %%
# Example test case
date = "2019-01-09"
expected = 9

# %%
result = run_day_of_year(Solution, date)
result

# %%
assert_day_of_year(result, expected)
