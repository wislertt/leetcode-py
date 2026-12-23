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
from helpers import assert_delete_middle, run_delete_middle
from solution import Solution

# %%
# Example test case
head_list: list[int] = [1, 3, 4, 7, 1, 2, 6]
expected: list[int] = [1, 3, 4, 1, 2, 6]

# %%
result = run_delete_middle(Solution, head_list)
result

# %%
assert_delete_middle(result, expected)
