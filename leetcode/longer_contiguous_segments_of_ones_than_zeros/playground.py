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
from helpers import assert_check_zero_ones, run_check_zero_ones
from solution import Solution

# %%
# Example test case
s = "1101"
expected = True

# %%
result = run_check_zero_ones(Solution, s)
result

# %%
assert_check_zero_ones(result, expected)
