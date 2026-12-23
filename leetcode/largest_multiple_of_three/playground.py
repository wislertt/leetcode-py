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
from helpers import assert_largest_multiple_of_three, run_largest_multiple_of_three
from solution import Solution

# %%
# Example test case
digits = [8, 1, 9]
expected = "981"

# %%
result = run_largest_multiple_of_three(Solution, digits)
result

# %%
assert_largest_multiple_of_three(result, expected)
