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
from helpers import assert_maximum_69_number, run_maximum_69_number
from solution import Solution

# %%
# Example test case
num = 9669
expected = 9969

# %%
result = run_maximum_69_number(Solution, num)
result

# %%
assert_maximum_69_number(result, expected)
