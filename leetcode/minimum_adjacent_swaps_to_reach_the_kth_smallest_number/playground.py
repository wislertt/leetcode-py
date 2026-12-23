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
from helpers import assert_get_min_swaps, run_get_min_swaps
from solution import Solution

# %%
# Example test case
num = "5489355142"
k = 4
expected = 2

# %%
result = run_get_min_swaps(Solution, num, k)
result

# %%
assert_get_min_swaps(result, expected)
