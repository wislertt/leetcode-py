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
from helpers import assert_sum_base, run_sum_base
from solution import Solution

# %%
# Example test case
n = 34
k = 6
expected = 9

# %%
result = run_sum_base(Solution, n, k)
result

# %%
assert_sum_base(result, expected)
