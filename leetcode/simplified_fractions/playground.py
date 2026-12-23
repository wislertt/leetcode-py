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
from helpers import assert_simplified_fractions, run_simplified_fractions
from solution import Solution

# %%
# Example test case
n = 4
expected = ["1/2", "1/3", "1/4", "2/3", "3/4"]

# %%
result = run_simplified_fractions(Solution, n)
result

# %%
assert_simplified_fractions(result, expected)
