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
from helpers import assert_tree_ancestor, run_tree_ancestor
from solution import TreeAncestor

# %%
# Example test case
operations = ["TreeAncestor"] + ["getKthAncestor"] * 3
inputs = [[7, [-1, 0, 0, 1, 1, 2, 2]], [3, 1], [5, 2], [6, 3]]
expected = [None, 1, 0, -1]

# %%
result, tree = run_tree_ancestor(TreeAncestor, operations, inputs)
print(result)
tree

# %%
assert_tree_ancestor(result, expected)
