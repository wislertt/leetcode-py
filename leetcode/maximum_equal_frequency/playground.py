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
from helpers import assert_max_equal_freq, run_max_equal_freq
from solution import Solution

# %%
# Example test case
nums = [2, 2, 1, 1, 5, 3, 3, 5]
expected = 7

# %%
result = run_max_equal_freq(Solution, nums)
result

# %%
assert_max_equal_freq(result, expected)
