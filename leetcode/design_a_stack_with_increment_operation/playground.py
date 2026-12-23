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
from helpers import assert_custom_stack, run_custom_stack
from solution import CustomStack

# %%
# Example test case
operations = [
    "CustomStack",
    "push",
    "push",
    "pop",
    "push",
    "push",
    "push",
    "increment",
    "increment",
    "pop",
    "pop",
    "pop",
    "pop",
]
inputs = [[3], [1], [2], [], [2], [3], [4], [5, 100], [2, 100], [], [], [], []]
expected = [None, None, None, 2, None, None, None, None, None, 103, 202, 201, -1]

# %%
result, stack = run_custom_stack(CustomStack, operations, inputs)
print(result)
stack

# %%
assert_custom_stack(result, expected)
