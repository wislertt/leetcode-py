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
from helpers import assert_bounded_blocking_queue, run_bounded_blocking_queue
from solution import BoundedBlockingQueue

# %%
# Example test case
producers = 1
consumers = 1
operations = [
    "BoundedBlockingQueue",
    "enqueue",
    "dequeue",
    "dequeue",
    "enqueue",
    "enqueue",
    "enqueue",
    "enqueue",
    "dequeue",
]
inputs = [[2], [1], [], [], [0], [2], [3], [4], []]
expected = [1, 0, 2, 2]

# %%
result = run_bounded_blocking_queue(BoundedBlockingQueue, producers, consumers, operations, inputs)
result

# %%
assert_bounded_blocking_queue(result, expected, producers, consumers)
