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
from helpers import assert_max_value, run_max_value
from solution import Solution

# %%
# Example test case
n = "-13"
x = 2
expected = "-123"

# %%
result = run_max_value(Solution, n, x)
result

# %%
assert_max_value(result, expected)
