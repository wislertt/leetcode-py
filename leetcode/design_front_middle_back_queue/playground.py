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
from helpers import assert_front_middle_back_queue, run_front_middle_back_queue
from solution import FrontMiddleBackQueue

# %%
# Example test case
operations = [
    "FrontMiddleBackQueue",
    "push_front",
    "push_back",
    "push_middle",
    "push_middle",
    "pop_front",
    "pop_middle",
    "pop_middle",
    "pop_back",
    "pop_front",
]
inputs = [[], [1], [2], [3], [4], [], [], [], [], []]
expected = [None, None, None, None, None, 1, 3, 4, 2, -1]

# %%
result, queue = run_front_middle_back_queue(FrontMiddleBackQueue, operations, inputs)
print(result)
queue

# %%
assert_front_middle_back_queue(result, expected)
