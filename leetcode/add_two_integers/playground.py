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
from helpers import assert_sum, run_sum
from solution import Solution

# %%
# Example test case
num1 = 12
num2 = 5
expected = 17

# %%
result = run_sum(Solution, num1, num2)
result

# %%
assert_sum(result, expected)
