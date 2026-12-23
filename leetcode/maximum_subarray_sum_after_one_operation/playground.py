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
from helpers import assert_max_sum_after_operation, run_max_sum_after_operation
from solution import Solution

# %%
# Example test case
nums = [2, -1, -4, -3]
expected = 17

# %%
result = run_max_sum_after_operation(Solution, nums)
result

# %%
assert_max_sum_after_operation(result, expected)
