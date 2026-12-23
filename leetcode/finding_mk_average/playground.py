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
from helpers import assert_mk_average, run_mk_average
from solution import MKAverage

# %%
# Example test case
operations = [
    "MKAverage",
    "addElement",
    "addElement",
    "calculateMKAverage",
    "addElement",
    "calculateMKAverage",
    "addElement",
    "addElement",
    "addElement",
    "calculateMKAverage",
]
inputs = [[3, 1], [3], [1], [], [10], [], [5], [5], [5], []]
expected = [None, None, None, -1, None, 3, None, None, None, 5]

# %%
result, obj = run_mk_average(MKAverage, operations, inputs)
print(result)
obj

# %%
assert_mk_average(result, expected)
