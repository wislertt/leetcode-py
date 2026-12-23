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
from helpers import assert_minimum_sum, run_minimum_sum
from solution import Solution

# %%
# Example test case
num = 2932
expected = 52

# %%
result = run_minimum_sum(Solution, num)
result

# %%
assert_minimum_sum(result, expected)
