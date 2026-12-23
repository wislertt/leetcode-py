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
from helpers import assert_trie_operations, run_trie_operations
from solution import Trie

# %%
# Example test case
operations = [
    "Trie",
    "insert",
    "insert",
    "count_words_equal_to",
    "count_words_starting_with",
    "erase",
    "count_words_equal_to",
    "count_words_starting_with",
    "erase",
    "count_words_starting_with",
]
inputs = [
    [],
    ["apple"],
    ["apple"],
    ["apple"],
    ["app"],
    ["apple"],
    ["apple"],
    ["app"],
    ["apple"],
    ["app"],
]
expected = [None, None, None, 2, 2, None, 1, 1, None, 0]

# %%
result, trie = run_trie_operations(Trie, operations, inputs)
print(result)
trie

# %%
assert_trie_operations(result, expected)
