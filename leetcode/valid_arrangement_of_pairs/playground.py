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
from helpers import assert_valid_arrangement, run_valid_arrangement
from solution import Solution

# %%
# Example test case
pairs = [[5, 1], [4, 5], [11, 9], [9, 4]]
expected = [[11, 9], [9, 4], [4, 5], [5, 1]]

# %%
result = run_valid_arrangement(Solution, pairs)
result

# %%
assert_valid_arrangement(result, expected)
