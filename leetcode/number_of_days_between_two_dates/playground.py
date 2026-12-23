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
from helpers import assert_days_between_dates, run_days_between_dates
from solution import Solution

# %%
# Example test case
date1 = "2019-06-29"
date2 = "2019-06-30"
expected = 1

# %%
result = run_days_between_dates(Solution, date1, date2)
result

# %%
assert_days_between_dates(result, expected)
