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
from helpers import assert_smallest_number, run_smallest_number
from solution import Solution

# %%
# Example test case
num = 310
expected = 103

# %%
result = run_smallest_number(Solution, num)
result

# %%
assert_smallest_number(result, expected)
