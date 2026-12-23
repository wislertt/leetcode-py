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
from helpers import assert_cashier, run_cashier
from solution import Cashier

# %%
# Example test case
operations = [
    "Cashier",
    "getBill",
    "getBill",
    "getBill",
    "getBill",
    "getBill",
    "getBill",
    "getBill",
]
inputs = [
    [3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100]],
    [[1, 2], [1, 2]],
    [[3, 7], [10, 10]],
    [[1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]],
    [[4], [10]],
    [[7, 3], [10, 10]],
    [[7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]],
    [[2, 3, 5], [5, 3, 2]],
]
expected = [None, 500.0, 4000.0, 800.0, 4000.0, 4000.0, 7350.0, 2500.0]

# %%
result, cashier = run_cashier(Cashier, operations, inputs)
print(result)
cashier

# %%
assert_cashier(result, expected)
