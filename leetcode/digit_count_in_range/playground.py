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
from helpers import assert_digits_count, run_digits_count
from solution import Solution

# %%
# Example test case
d: int = 1
low: int = 1
high: int = 13
expected: int = 6

# %%
result = run_digits_count(Solution, d, low, high)
result

# %%
assert_digits_count(result, expected)
