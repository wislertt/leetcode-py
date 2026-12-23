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
from helpers import assert_find_min_fibonacci_numbers, run_find_min_fibonacci_numbers
from solution import Solution

# %%
# Example test case
k = 7
expected = 2

# %%
result = run_find_min_fibonacci_numbers(Solution, k)
result

# %%
assert_find_min_fibonacci_numbers(result, expected)
