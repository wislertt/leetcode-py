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
from helpers import assert_reformat_number, run_reformat_number
from solution import Solution

# %%
# Example test case
number = "1-23-45 6"
expected = "123-456"

# %%
result = run_reformat_number(Solution, number)
result

# %%
assert_reformat_number(result, expected)
