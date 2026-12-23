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
from helpers import assert_count_good_triplets, run_count_good_triplets
from solution import Solution

# %%
# Example test case
arr = [3, 0, 1, 1, 9, 7]
a = 7
b = 2
c = 3
expected = 4

# %%
result = run_count_good_triplets(Solution, arr, a, b, c)
result

# %%
assert_count_good_triplets(result, expected)
