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
from helpers import assert_combination_iterator, run_combination_iterator
from solution import CombinationIterator

# %%
# Example test case
operations = ["CombinationIterator", "next", "hasNext", "next", "hasNext", "next", "hasNext"]
inputs: list[list[str | int]] = [["abc", 2], [], [], [], [], [], []]
expected = [None, "ab", True, "ac", True, "bc", False]

# %%
result, iterator = run_combination_iterator(CombinationIterator, operations, inputs)
print(result)
iterator

# %%
assert_combination_iterator(result, expected)
