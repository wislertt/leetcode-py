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
from helpers import assert_sort_linked_list, run_sort_linked_list
from solution import Solution

# %%
# Example test case
head_list = [0, 2, -5, 5, 10, -10]
expected_list = [-10, -5, 0, 2, 5, 10]

# %%
result = run_sort_linked_list(Solution, head_list)
result

# %%
assert_sort_linked_list(result, expected_list)
