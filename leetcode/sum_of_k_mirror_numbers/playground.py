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
from helpers import assert_k_mirror, run_k_mirror
from solution import Solution

# %%
# Example test case
k = 2
n = 5
expected = 25

# %%
result = run_k_mirror(Solution, k, n)
result

# %%
assert_k_mirror(result, expected)
