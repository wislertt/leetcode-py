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
from helpers import assert_maximum_good, run_maximum_good
from solution import Solution

# %%
# Example test case
statements = [[2, 1, 2], [1, 2, 2], [2, 0, 2]]
expected = 2

# %%
result = run_maximum_good(Solution, statements)
result

# %%
assert_maximum_good(result, expected)
