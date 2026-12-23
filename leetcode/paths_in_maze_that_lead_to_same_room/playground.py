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
from helpers import assert_number_of_paths, run_number_of_paths
from solution import Solution

# %%
# Example test case
n = 5
corridors = [[1, 2], [5, 2], [4, 1], [2, 4], [3, 1], [3, 4]]
expected = 2

# %%
result = run_number_of_paths(Solution, n, corridors)
result

# %%
assert_number_of_paths(result, expected)
