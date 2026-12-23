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
from helpers import assert_skiplist, run_skiplist
from solution import Skiplist

# %%
# Example test case
operations = [
    "Skiplist",
    "add",
    "add",
    "add",
    "search",
    "add",
    "search",
    "erase",
    "erase",
    "search",
]
inputs = [[], [1], [2], [3], [0], [4], [1], [0], [1], [1]]
expected = [None, None, None, None, False, None, True, False, True, False]

# %%
result, skiplist = run_skiplist(Skiplist, operations, inputs)
print(result)
skiplist

# %%
assert_skiplist(result, expected)
