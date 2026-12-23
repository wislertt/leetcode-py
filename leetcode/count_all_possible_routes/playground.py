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
from helpers import assert_count_routes, run_count_routes
from solution import Solution

# %%
# Example test case
locations = [2, 3, 6, 8, 4]
start = 1
finish = 3
fuel = 5
expected = 4

# %%
result = run_count_routes(Solution, locations, start, finish, fuel)
result

# %%
assert_count_routes(result, expected)
