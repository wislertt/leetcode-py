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
from helpers import (
    assert_subarrays_with_more_zeros_than_ones,
    run_subarrays_with_more_zeros_than_ones,
)
from solution import Solution

# %%
# Example test case
nums = [0, 1, 1, 0, 1]
expected = 9

# %%
result = run_subarrays_with_more_zeros_than_ones(Solution, nums)
result

# %%
assert_subarrays_with_more_zeros_than_ones(result, expected)
