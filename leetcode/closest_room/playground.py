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
from helpers import assert_closest_room, run_closest_room
from solution import Solution

# %%
# Example test case
rooms = [[2, 2], [1, 2], [3, 2]]
queries = [[3, 1], [3, 3], [5, 2]]
expected = [3, -1, 3]

# %%
result = run_closest_room(Solution, rooms, queries)
result

# %%
assert_closest_room(result, expected)
