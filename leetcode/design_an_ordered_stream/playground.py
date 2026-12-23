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
from helpers import assert_ordered_stream, run_ordered_stream
from solution import OrderedStream

# %%
# Example test case
operations = ["OrderedStream", "insert", "insert", "insert", "insert", "insert"]
inputs = [[5], [3, "ccccc"], [1, "aaaaa"], [2, "bbbbb"], [5, "eeeee"], [4, "ddddd"]]
expected = [None, [], ["aaaaa"], ["bbbbb", "ccccc"], [], ["ddddd", "eeeee"]]

# %%
result, stream = run_ordered_stream(OrderedStream, operations, inputs)
print(result)
stream

# %%
assert_ordered_stream(result, expected)
