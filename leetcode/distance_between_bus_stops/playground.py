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
from helpers import assert_distance_between_bus_stops, run_distance_between_bus_stops
from solution import Solution

# %%
# Example test case
distance = [1, 2, 3, 4]
start = 0
destination = 1
expected = 1

# %%
result = run_distance_between_bus_stops(Solution, distance, start, destination)
result

# %%
assert_distance_between_bus_stops(result, expected)
