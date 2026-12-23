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
from helpers import assert_minimum_hamming_distance, run_minimum_hamming_distance
from solution import Solution

# %%
# Example test case
source = [1, 2, 3, 4]
target = [2, 1, 4, 5]
allowed_swaps = [[0, 1], [2, 3]]
expected = 1

# %%
result = run_minimum_hamming_distance(Solution, source, target, allowed_swaps)
result

# %%
assert_minimum_hamming_distance(result, expected)
