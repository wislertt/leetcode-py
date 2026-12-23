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
from helpers import assert_get_kth, run_get_kth
from solution import Solution

# %%
# Example test case
lo = 12
hi = 15
k = 2
expected = 13

# %%
result = run_get_kth(Solution, lo, hi, k)
result

# %%
assert_get_kth(result, expected)
