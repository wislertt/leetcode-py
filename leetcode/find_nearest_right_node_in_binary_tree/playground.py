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
from helpers import assert_find_nearest_right_node, run_find_nearest_right_node
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, 2, 3, None, 4, 5, 6]
u_val = 4
expected = 5

# %%
result = run_find_nearest_right_node(Solution, root_list, u_val)
result

# %%
assert_find_nearest_right_node(result, expected)
