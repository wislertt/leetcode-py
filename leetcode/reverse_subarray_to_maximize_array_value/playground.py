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
from helpers import assert_max_value_after_reverse, run_max_value_after_reverse
from solution import Solution

# %%
# Example test case
nums = [2, 3, 1, 5, 4]
expected = 10

# %%
result = run_max_value_after_reverse(Solution, nums)
result

# %%
assert_max_value_after_reverse(result, expected)
