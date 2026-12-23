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
from helpers import assert_bitwise_complement, run_bitwise_complement
from solution import Solution

# %%
# Example test case
n = 5
expected = 2

# %%
result = run_bitwise_complement(Solution, n)
result

# %%
assert_bitwise_complement(result, expected)
