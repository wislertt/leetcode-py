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
from helpers import assert_copy_random_binary_tree, run_copy_random_binary_tree
from solution import Solution

# %%
# Example test case (each node is [val, random_index])
nodes: list[list[int | None] | None] = [[1, None], None, [4, 3], [7, 0]]
expected: list[list[int | None] | None] = [[1, None], None, [4, 3], [7, 0]]

# %%
result = run_copy_random_binary_tree(Solution, nodes)
result

# %%
assert_copy_random_binary_tree(result, expected)
