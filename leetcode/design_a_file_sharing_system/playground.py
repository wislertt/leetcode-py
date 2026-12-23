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
from helpers import assert_file_sharing, run_file_sharing
from solution import FileSharing

# %%
# Example test case
operations = [
    "FileSharing",
    "join",
    "join",
    "join",
    "request",
    "request",
    "leave",
    "request",
    "leave",
    "join",
]
inputs = [[4], [[1, 2]], [[2, 3]], [[4]], [1, 3], [2, 2], [1], [2, 1], [2], [[]]]
expected = [None, 1, 2, 3, [2], [1, 2], None, [], None, 1]

# %%
result, system = run_file_sharing(FileSharing, operations, inputs)
print(result)
system

# %%
assert_file_sharing(result, expected)
