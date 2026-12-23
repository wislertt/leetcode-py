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
from helpers import assert_get_decimal_value, run_get_decimal_value
from solution import Solution

# %%
# Example test case
head_list = [1, 0, 1]
expected = 5

# %%
result = run_get_decimal_value(Solution, head_list)
result

# %%
assert_get_decimal_value(result, expected)
