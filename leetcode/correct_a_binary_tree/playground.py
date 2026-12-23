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
from helpers import assert_correct_binary_tree, run_correct_binary_tree
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, 2, 3]
from_node = 2
to_node = 3
expected_list: list[int | None] = [1, None, 3]

# %%
result = run_correct_binary_tree(Solution, root_list, from_node, to_node)
result

# %%
assert_correct_binary_tree(result, expected_list)
