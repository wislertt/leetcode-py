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
from helpers import assert_bitset, run_bitset
from solution import Bitset

# %%
# Example test case
operations = [
    "Bitset",
    "fix",
    "fix",
    "flip",
    "all",
    "unfix",
    "flip",
    "one",
    "unfix",
    "count",
    "toString",
]
inputs = [[5], [3], [1], [], [], [0], [], [], [0], [], []]
expected = [None, None, None, None, False, None, None, True, None, 2, "01010"]

# %%
result, bitset = run_bitset(Bitset, operations, inputs)
print(result)
bitset

# %%
assert_bitset(result, expected)
