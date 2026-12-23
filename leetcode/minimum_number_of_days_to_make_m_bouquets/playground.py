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
from helpers import assert_min_days, run_min_days
from solution import Solution

# %%
# Example test case
bloom_day = [1, 10, 3, 10, 2]
m = 3
k = 1
expected = 3

# %%
result = run_min_days(Solution, bloom_day, m, k)
result

# %%
assert_min_days(result, expected)
