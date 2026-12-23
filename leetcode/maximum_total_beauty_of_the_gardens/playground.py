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
from helpers import assert_maximum_beauty, run_maximum_beauty
from solution import Solution

# %%
# Example test case
flowers = [1, 3, 1, 1]
new_flowers = 7
target = 6
full = 12
partial = 1
expected = 14

# %%
result = run_maximum_beauty(Solution, flowers, new_flowers, target, full, partial)
result

# %%
assert_maximum_beauty(result, expected)
