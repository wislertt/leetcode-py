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
from helpers import assert_eaten_apples, run_eaten_apples
from solution import Solution

# %%
# Example test case
apples = [1, 2, 3, 5, 2]
days = [3, 2, 1, 4, 2]
expected = 7

# %%
result = run_eaten_apples(Solution, apples, days)
result

# %%
assert_eaten_apples(result, expected)
