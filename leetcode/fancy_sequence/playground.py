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
from helpers import assert_fancy, run_fancy
from solution import Fancy

# %%
# Example test case
operations = [
    "Fancy",
    "append",
    "add_all",
    "append",
    "mult_all",
    "get_index",
    "add_all",
    "append",
    "mult_all",
    "get_index",
    "get_index",
    "get_index",
]
inputs = [[], [2], [3], [7], [2], [0], [3], [10], [2], [0], [1], [2]]
expected = [None, None, None, None, None, 10, None, None, None, 26, 34, 20]

# %%
result, fancy = run_fancy(Fancy, operations, inputs)
print(result)
fancy

# %%
assert_fancy(result, expected)
