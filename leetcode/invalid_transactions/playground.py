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
from helpers import assert_invalid_transactions, run_invalid_transactions
from solution import Solution

# %%
# Example test case
transactions = ["alice,20,800,mtv", "alice,50,100,beijing"]
expected = ["alice,20,800,mtv", "alice,50,100,beijing"]

# %%
result = run_invalid_transactions(Solution, transactions)
result

# %%
assert_invalid_transactions(result, expected)
