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
from helpers import assert_min_operations_to_flip, run_min_operations_to_flip
from solution import Solution

# %%
# Example test case
expression = "1&(0|1)"
expected = 1

# %%
result = run_min_operations_to_flip(Solution, expression)
result

# %%
assert_min_operations_to_flip(result, expected)
