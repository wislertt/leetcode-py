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
from helpers import assert_atm, run_atm
from solution import ATM

# %%
# Example test case
operations = ["ATM", "deposit", "withdraw", "deposit", "withdraw", "withdraw"]
inputs = [[], [[0, 0, 1, 2, 1]], [600], [[0, 1, 0, 1, 1]], [600], [550]]
expected = [None, None, [0, 0, 1, 0, 1], None, [-1], [0, 1, 0, 0, 1]]

# %%
result, atm = run_atm(ATM, operations, inputs)
print(result)
atm

# %%
assert_atm(result, expected)
