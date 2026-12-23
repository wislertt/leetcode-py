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
from helpers import assert_max_depth_bst, run_max_depth_bst
from solution import Solution

# %%
# Example test case
order = [2, 1, 4, 3]
expected = 3

# %%
result = run_max_depth_bst(Solution, order)
result

# %%
assert_max_depth_bst(result, expected)
