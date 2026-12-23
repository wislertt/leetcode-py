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
from helpers import assert_kth_factor, run_kth_factor
from solution import Solution

# %%
# Example test case
n = 12
k = 3
expected = 3

# %%
result = run_kth_factor(Solution, n, k)
result

# %%
assert_kth_factor(result, expected)
