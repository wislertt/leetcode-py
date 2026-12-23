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
from helpers import assert_reformat_date, run_reformat_date
from solution import Solution

# %%
# Example test case
date = "20th Oct 2052"
expected = "2052-10-20"

# %%
result = run_reformat_date(Solution, date)
result

# %%
assert_reformat_date(result, expected)
