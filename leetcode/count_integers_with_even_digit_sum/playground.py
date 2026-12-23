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
from helpers import assert_count_even, run_count_even
from solution import Solution

# %%
# Example test case
num = 30
expected = 14

# %%
result = run_count_even(Solution, num)
result

# %%
assert_count_even(result, expected)
