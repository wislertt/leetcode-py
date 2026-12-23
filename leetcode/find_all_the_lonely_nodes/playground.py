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
from helpers import assert_get_lonely_nodes, run_get_lonely_nodes
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, 2, 3, None, 4]
expected = [4]

# %%
result = run_get_lonely_nodes(Solution, root_list)
result

# %%
assert_get_lonely_nodes(result, expected)
