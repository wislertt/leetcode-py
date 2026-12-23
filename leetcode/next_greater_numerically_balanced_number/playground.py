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
from helpers import assert_next_beautiful_number, run_next_beautiful_number
from solution import Solution

# %%
# Example test case
n = 1000
expected = 1333

# %%
result = run_next_beautiful_number(Solution, n)
result

# %%
assert_next_beautiful_number(result, expected)
