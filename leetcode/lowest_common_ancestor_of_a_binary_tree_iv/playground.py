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
from helpers import assert_lowest_common_ancestor, run_lowest_common_ancestor
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
node_vals = [4, 7]
expected_val = 2

# %%
result = run_lowest_common_ancestor(Solution, root_list, node_vals)
result

# %%
assert_lowest_common_ancestor(result, expected_val)
