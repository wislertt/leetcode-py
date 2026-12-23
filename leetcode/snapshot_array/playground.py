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
from helpers import assert_snapshot_array, run_snapshot_array
from solution import SnapshotArray

# %%
# Example test case
operations = ["SnapshotArray", "set", "snap", "set", "get"]
inputs = [[3], [0, 5], [], [0, 6], [0, 0]]
expected = [None, None, 0, None, 5]

# %%
result, snapshot_arr = run_snapshot_array(SnapshotArray, operations, inputs)
print(result)
snapshot_arr

# %%
assert_snapshot_array(result, expected)
