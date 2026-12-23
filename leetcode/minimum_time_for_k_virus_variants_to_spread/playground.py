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
from helpers import assert_min_days_k_variants, run_min_days_k_variants
from solution import Solution

# %%
# Example test case
points = [[1, 1], [6, 1]]
k = 2
expected = 3

# %%
result = run_min_days_k_variants(Solution, points, k)
result

# %%
assert_min_days_k_variants(result, expected)
