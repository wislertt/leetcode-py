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
from helpers import assert_sum_of_three, run_sum_of_three
from solution import Solution

# %%
# Example test case
num = 33
expected = [10, 11, 12]

# %%
result = run_sum_of_three(Solution, num)
result

# %%
assert_sum_of_three(result, expected)
