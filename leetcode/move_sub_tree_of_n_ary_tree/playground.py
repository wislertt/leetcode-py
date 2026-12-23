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
from helpers import assert_move_sub_tree, run_move_sub_tree
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8]
p = 4
q = 1
expected_list: list[int | None] = [1, None, 2, 3, 4, None, 5, None, 6, None, 7, 8]

# %%
result = run_move_sub_tree(Solution, root_list, p, q)
result

# %%
assert_move_sub_tree(result, expected_list)
