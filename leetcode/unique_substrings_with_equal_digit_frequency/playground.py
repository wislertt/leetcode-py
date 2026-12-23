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
from helpers import assert_equal_digit_frequency, run_equal_digit_frequency
from solution import Solution

# %%
# Example test case
s = "1212"
expected = 5

# %%
result = run_equal_digit_frequency(Solution, s)
result

# %%
assert_equal_digit_frequency(result, expected)
