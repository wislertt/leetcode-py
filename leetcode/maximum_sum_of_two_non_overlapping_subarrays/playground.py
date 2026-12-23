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
from helpers import assert_max_sum_two_no_overlap, run_max_sum_two_no_overlap
from solution import Solution

# %%
# Example test case
nums = [0, 6, 5, 2, 2, 5, 1, 9, 4]
first_len = 1
second_len = 2
expected = 20

# %%
result = run_max_sum_two_no_overlap(Solution, nums, first_len, second_len)
result

# %%
assert_max_sum_two_no_overlap(result, expected)
