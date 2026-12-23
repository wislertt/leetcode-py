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
from helpers import assert_dinner_plate_stacks, run_dinner_plate_stacks
from solution import DinnerPlates

# %%
# Example test case
operations = [
    "DinnerPlates",
    "push",
    "push",
    "push",
    "push",
    "push",
    "popAtStack",
    "push",
    "push",
    "popAtStack",
    "popAtStack",
    "pop",
    "pop",
    "pop",
    "pop",
    "pop",
]
inputs: list[list[int]] = [
    [2],
    [1],
    [2],
    [3],
    [4],
    [5],
    [0],
    [20],
    [21],
    [0],
    [2],
    [],
    [],
    [],
    [],
    [],
]
expected = [None, None, None, None, None, None, 2, None, None, 20, 21, 5, 4, 3, 1, -1]

# %%
result, plates = run_dinner_plate_stacks(DinnerPlates, operations, inputs)
print(result)
plates

# %%
assert_dinner_plate_stacks(result, expected)
