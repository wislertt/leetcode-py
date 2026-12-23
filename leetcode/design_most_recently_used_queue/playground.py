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
from helpers import assert_mru_queue, run_mru_queue
from solution import MRUQueue

# %%
# Example test case
operations = ["MRUQueue", "fetch", "fetch", "fetch", "fetch"]
inputs = [[8], [3], [5], [2], [8]]
expected = [None, 3, 6, 2, 2]

# %%
result, queue = run_mru_queue(MRUQueue, operations, inputs)
print(result)
queue

# %%
assert_mru_queue(result, expected)
