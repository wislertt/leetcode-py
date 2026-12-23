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
from helpers import assert_running_sum, run_running_sum
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4]
expected = [1, 3, 6, 10]

# %%
result = run_running_sum(Solution, nums)
result

# %%
assert_running_sum(result, expected)
