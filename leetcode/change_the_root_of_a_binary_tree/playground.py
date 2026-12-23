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
from helpers import assert_flip_binary_tree, run_flip_binary_tree
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
leaf_val = 7
expected_list: list[int | None] = [7, 2, None, 5, 4, 3, 6, None, None, None, 1, None, None, 0, 8]

# %%
result = run_flip_binary_tree(Solution, root_list, leaf_val)
result

# %%
assert_flip_binary_tree(result, expected_list)
