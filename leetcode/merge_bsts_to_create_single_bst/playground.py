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
from helpers import assert_can_merge, run_can_merge
from solution import Solution

# %%
# Example test case
tree_lists: list[list[int | None]] = [[2, 1], [3, 2, 5], [5, 4]]
expected_list: list[int | None] = [3, 2, 5, 1, None, 4]

# %%
result = run_can_merge(Solution, tree_lists)
result

# %%
assert_can_merge(result, expected_list)
