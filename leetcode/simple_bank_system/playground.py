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
from helpers import assert_bank, run_bank
from solution import Bank

# %%
# Example test case
operations = ["Bank", "withdraw", "transfer", "deposit", "transfer", "withdraw"]
inputs = [[[10, 100, 20, 50, 30]], [3, 10], [5, 1, 20], [5, 20], [3, 4, 15], [10, 50]]
expected = [None, True, True, True, False, False]

# %%
result, bank = run_bank(Bank, operations, inputs)
print(result)
bank

# %%
assert_bank(result, expected)
