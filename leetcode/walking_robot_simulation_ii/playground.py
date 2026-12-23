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
from helpers import assert_robot, run_robot
from solution import Robot

# %%
# Example test case
operations = [
    "Robot",
    "step",
    "step",
    "getPos",
    "getDir",
    "step",
    "step",
    "step",
    "getPos",
    "getDir",
]
inputs = [[6, 3], [2], [2], [], [], [2], [1], [4], [], []]
expected = [None, None, None, [4, 0], "East", None, None, None, [1, 2], "West"]

# %%
result, robot = run_robot(Robot, operations, inputs)
print(result)
robot

# %%
assert_robot(result, expected)
