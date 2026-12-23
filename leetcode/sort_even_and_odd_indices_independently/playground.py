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
from helpers import assert_sort_even_odd, run_sort_even_odd
from solution import Solution

# %%
# Example test case
nums = [4, 1, 2, 3]
expected = [2, 3, 4, 1]

# %%
result = run_sort_even_odd(Solution, nums)
result

# %%
assert_sort_even_odd(result, expected)
