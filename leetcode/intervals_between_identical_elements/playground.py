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
from helpers import assert_get_distances, run_get_distances
from solution import Solution

# %%
# Example test case
arr = [2, 1, 3, 1, 2, 3, 3]
expected = [4, 2, 7, 2, 4, 4, 5]

# %%
result = run_get_distances(Solution, arr)
result

# %%
assert_get_distances(result, expected)
