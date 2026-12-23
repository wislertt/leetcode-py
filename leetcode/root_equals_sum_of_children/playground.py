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
from helpers import assert_check_tree, run_check_tree
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [10, 4, 6]
expected = True

# %%
result = run_check_tree(Solution, root_list)
result

# %%
assert_check_tree(result, expected)
