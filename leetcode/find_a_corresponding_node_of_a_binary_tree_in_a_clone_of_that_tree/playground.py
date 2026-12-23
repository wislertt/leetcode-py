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
from helpers import assert_get_target_copy, run_get_target_copy
from solution import Solution

# %%
# Example test case
tree_list: list[int | None] = [7, 4, 3, None, None, 6, 19]
target_val = 3
expected = 3

# %%
result = run_get_target_copy(Solution, tree_list, target_val)
result

# %%
assert_get_target_copy(result, expected)
