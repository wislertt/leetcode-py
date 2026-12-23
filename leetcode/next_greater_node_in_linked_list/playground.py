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
from helpers import assert_next_larger_nodes, run_next_larger_nodes
from solution import Solution

# %%
# Example test case
head_list = [2, 7, 4, 3, 5]
expected = [7, 0, 5, 5, 0]

# %%
result = run_next_larger_nodes(Solution, head_list)
result

# %%
assert_next_larger_nodes(result, expected)
