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
from helpers import assert_product_of_the_last_k_numbers, run_product_of_the_last_k_numbers
from solution import ProductOfNumbers

# %%
# Example test case
operations = [
    "ProductOfNumbers",
    "add",
    "add",
    "add",
    "add",
    "add",
    "getProduct",
    "getProduct",
    "getProduct",
    "add",
    "getProduct",
]
inputs = [[], [3], [0], [2], [5], [4], [2], [3], [4], [8], [2]]
expected = [None, None, None, None, None, None, 20, 40, 0, None, 32]

# %%
result, stream = run_product_of_the_last_k_numbers(ProductOfNumbers, operations, inputs)
print(result)
stream

# %%
assert_product_of_the_last_k_numbers(result, expected)
