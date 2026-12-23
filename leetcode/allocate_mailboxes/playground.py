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
from helpers import assert_min_distance, run_min_distance
from solution import Solution

# %%
# Example test case
houses = [1, 4, 8, 10, 20]
k = 3
expected = 5

# %%
result = run_min_distance(Solution, houses, k)
result

# %%
assert_min_distance(result, expected)
