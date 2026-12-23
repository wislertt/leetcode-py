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
from helpers import assert_bst_from_preorder, run_bst_from_preorder
from solution import Solution

# %%
# Example test case
preorder = [8, 5, 1, 7, 10, 12]
expected_list: list[int | None] = [8, 5, 10, 1, 7, None, 12]

# %%
result = run_bst_from_preorder(Solution, preorder)
result

# %%
assert_bst_from_preorder(result, expected_list)
