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
from helpers import assert_max_size_slices, run_max_size_slices
from solution import Solution

# %%
# Example test case
slices = [1, 2, 3, 4, 5, 6]
expected = 10

# %%
result = run_max_size_slices(Solution, slices)
result

# %%
assert_max_size_slices(result, expected)
