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
from helpers import assert_count_combinations, run_count_combinations
from solution import Solution

# %%
# Example test case
pieces = ["rook"]
positions = [[1, 1]]
expected = 15

# %%
result = run_count_combinations(Solution, pieces, positions)
result

# %%
assert_count_combinations(result, expected)
