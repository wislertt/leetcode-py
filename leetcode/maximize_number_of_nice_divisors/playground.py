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
from helpers import assert_max_nice_divisors, run_max_nice_divisors
from solution import Solution

# %%
# Example test case
prime_factors = 5
expected = 6

# %%
result = run_max_nice_divisors(Solution, prime_factors)
result

# %%
assert_max_nice_divisors(result, expected)
