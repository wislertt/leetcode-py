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
from helpers import assert_sum_zero, run_sum_zero
from solution import Solution

# %%
# Example test case
n = 5

# %%
result = run_sum_zero(Solution, n)
result

# %%
assert_sum_zero(result, n)
