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
from helpers import assert_digit_sum, run_digit_sum
from solution import Solution

# %%
# Example test case
s = "11111222223"
k = 3
expected = "135"

# %%
result = run_digit_sum(Solution, s, k)
result

# %%
assert_digit_sum(result, expected)
