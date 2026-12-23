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
from helpers import assert_can_distribute, run_can_distribute
from solution import Solution

# %%
# Example test case
nums = [1, 1, 2, 2]
quantity = [2, 2]
expected = True

# %%
result = run_can_distribute(Solution, nums, quantity)
result

# %%
assert_can_distribute(result, expected)
