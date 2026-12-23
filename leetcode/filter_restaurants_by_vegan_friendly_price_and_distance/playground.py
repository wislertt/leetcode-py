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
from helpers import assert_filter_restaurants, run_filter_restaurants
from solution import Solution

# %%
# Example test case
restaurants = [
    [1, 4, 1, 40, 10],
    [2, 8, 0, 50, 5],
    [3, 8, 1, 30, 4],
    [4, 10, 0, 10, 3],
    [5, 1, 1, 15, 1],
]
vegan_friendly = 1
max_price = 50
max_distance = 10
expected = [3, 1, 5]

# %%
result = run_filter_restaurants(Solution, restaurants, vegan_friendly, max_price, max_distance)
result

# %%
assert_filter_restaurants(result, expected)
