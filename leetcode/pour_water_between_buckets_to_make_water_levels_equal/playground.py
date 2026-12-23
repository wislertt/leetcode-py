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
from helpers import assert_equalize_water, run_equalize_water
from solution import Solution

# %%
# Example test case
buckets = [1, 2, 7]
loss = 80
expected = 2.0

# %%
result = run_equalize_water(Solution, buckets, loss)
result

# %%
assert_equalize_water(result, expected)
