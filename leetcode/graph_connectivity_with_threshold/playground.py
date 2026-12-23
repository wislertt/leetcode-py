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
from helpers import assert_are_connected, run_are_connected
from solution import Solution

# %%
# Example test case
n = 6
threshold = 2
queries = [[1, 4], [2, 5], [3, 6]]
expected = [False, False, True]

# %%
result = run_are_connected(Solution, n, threshold, queries)
result

# %%
assert_are_connected(result, expected)
