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
from helpers import assert_get_maximum_consecutive, run_get_maximum_consecutive
from solution import Solution

# %%
# Example test case
coins = [1, 3]
expected = 2

# %%
result = run_get_maximum_consecutive(Solution, coins)
result

# %%
assert_get_maximum_consecutive(result, expected)
