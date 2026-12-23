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
from helpers import assert_num_prime_arrangements, run_num_prime_arrangements
from solution import Solution

# %%
# Example test case
n = 5
expected = 12

# %%
result = run_num_prime_arrangements(Solution, n)
result

# %%
assert_num_prime_arrangements(result, expected)
