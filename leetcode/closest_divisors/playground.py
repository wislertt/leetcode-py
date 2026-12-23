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
from helpers import assert_closest_divisors, run_closest_divisors
from solution import Solution

# %%
# Example test case
num = 8
expected = [3, 3]

# %%
result = run_closest_divisors(Solution, num)
result

# %%
assert_closest_divisors(result, expected)
