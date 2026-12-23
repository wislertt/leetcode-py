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
from helpers import assert_sort_by_bits, run_sort_by_bits
from solution import Solution

# %%
# Example test case
arr = [0, 1, 2, 3, 4, 5, 6, 7, 8]
expected = [0, 1, 2, 4, 8, 3, 5, 6, 7]

# %%
result = run_sort_by_bits(Solution, arr)
result

# %%
assert_sort_by_bits(result, expected)
