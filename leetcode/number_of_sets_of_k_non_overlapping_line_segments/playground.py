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
from helpers import assert_number_of_sets, run_number_of_sets
from solution import Solution

# %%
# Example test case
n = 4
k = 2
expected = 5

# %%
result = run_number_of_sets(Solution, n, k)
result

# %%
assert_number_of_sets(result, expected)
