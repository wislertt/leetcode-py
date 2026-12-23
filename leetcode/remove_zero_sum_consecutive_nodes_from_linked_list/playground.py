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
from helpers import assert_remove_zero_sum_sublists, run_remove_zero_sum_sublists
from solution import Solution

# %%
# Example test case
head_list = [1, 2, -3, 3, 1]
expected_list = [3, 1]

# %%
result = run_remove_zero_sum_sublists(Solution, head_list)
result

# %%
assert_remove_zero_sum_sublists(result, head_list, expected_list)
