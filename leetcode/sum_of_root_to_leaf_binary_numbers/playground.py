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
from helpers import assert_sum_root_to_leaf, run_sum_root_to_leaf
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, 0, 1, 0, 1, 0, 1]
expected: int = 22

# %%
result = run_sum_root_to_leaf(Solution, root_list)
result

# %%
assert_sum_root_to_leaf(result, expected)
