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
from helpers import assert_movie_renting_system, run_movie_renting_system
from solution import MovieRentingSystem

# %%
# Example test case
operations = ["MovieRentingSystem", "search", "rent", "rent", "report", "drop", "search"]
inputs = [
    [3, [[0, 1, 5], [0, 2, 6], [0, 3, 7], [1, 1, 4], [1, 2, 7], [2, 1, 5]]],
    [1],
    [0, 1],
    [1, 2],
    [],
    [1, 2],
    [2],
]
expected = [None, [1, 0, 2], None, None, [[0, 1], [1, 2]], None, [0, 1]]

# %%
result, system = run_movie_renting_system(MovieRentingSystem, operations, inputs)
print(result)
system

# %%
assert_movie_renting_system(result, expected)
