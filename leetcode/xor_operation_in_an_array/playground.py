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
from helpers import assert_xor_operation, run_xor_operation
from solution import Solution

# %%
# Example test case
n = 5
start = 0
expected = 8

# %%
result = run_xor_operation(Solution, n, start)
result

# %%
assert_xor_operation(result, expected)
