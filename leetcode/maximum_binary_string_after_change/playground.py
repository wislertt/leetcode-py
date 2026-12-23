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
from helpers import assert_maximum_binary_string, run_maximum_binary_string
from solution import Solution

# %%
# Example test case
binary = "000110"
expected = "111011"

# %%
result = run_maximum_binary_string(Solution, binary)
result

# %%
assert_maximum_binary_string(result, expected)
