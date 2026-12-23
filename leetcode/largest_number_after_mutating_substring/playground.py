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
from helpers import assert_maximum_number, run_maximum_number
from solution import Solution

# %%
# Example test case
num = "132"
change = [9, 8, 5, 0, 3, 6, 4, 2, 6, 8]
expected = "832"

# %%
result = run_maximum_number(Solution, num, change)
result

# %%
assert_maximum_number(result, expected)
