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
from helpers import assert_encrypter, run_encrypter
from solution import Encrypter

# %%
# Example test case
operations = ["Encrypter", "encrypt", "decrypt"]
inputs = [
    [
        ["a", "b", "c", "d"],
        ["ei", "zf", "ei", "am"],
        ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"],
    ],
    ["abcd"],
    ["eizfeiam"],
]
expected = [None, "eizfeiam", 2]

# %%
result, encrypter = run_encrypter(Encrypter, operations, inputs)
print(result)
encrypter

# %%
assert_encrypter(result, expected)
