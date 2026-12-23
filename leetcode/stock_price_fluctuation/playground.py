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
from helpers import assert_stock_price_fluctuation, run_stock_price_fluctuation
from solution import StockPrice

# %%
# Example test case
operations = [
    "StockPrice",
    "update",
    "update",
    "current",
    "maximum",
    "update",
    "maximum",
    "update",
    "minimum",
]
inputs = [[], [1, 10], [2, 5], [], [], [1, 3], [], [4, 2], []]
expected = [None, None, None, 5, 10, None, 5, None, 2]

# %%
result, stock = run_stock_price_fluctuation(StockPrice, operations, inputs)
print(result)
stock

# %%
assert_stock_price_fluctuation(result, expected)
