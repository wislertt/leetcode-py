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
from helpers import assert_path_in_zig_zag_tree, run_path_in_zig_zag_tree
from solution import Solution

# %%
# Example test case
label = 14
expected = [1, 3, 4, 14]

# %%
result = run_path_in_zig_zag_tree(Solution, label)
result

# %%
assert_path_in_zig_zag_tree(result, expected)
