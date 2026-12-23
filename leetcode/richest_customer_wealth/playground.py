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
from helpers import assert_maximum_wealth, run_maximum_wealth
from solution import Solution

# %%
# Example test case
accounts = [[1, 2, 3], [3, 2, 1]]
expected = 6

# %%
result = run_maximum_wealth(Solution, accounts)
result

# %%
assert_maximum_wealth(result, expected)
