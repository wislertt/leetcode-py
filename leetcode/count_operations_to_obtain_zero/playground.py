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
from helpers import assert_count_operations, run_count_operations
from solution import Solution

# %%
# Example test case
num1 = 2
num2 = 3
expected = 3

# %%
result = run_count_operations(Solution, num1, num2)
result

# %%
assert_count_operations(result, expected)
