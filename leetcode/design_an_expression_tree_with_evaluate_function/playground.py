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
from helpers import assert_build_tree, run_build_tree
from solution import TreeBuilder

# %%
# Example test case
postfix = ["3", "4", "+", "2", "*", "7", "/"]
expected = 2

# %%
result = run_build_tree(TreeBuilder, postfix)
result

# %%
assert_build_tree(result, expected)
