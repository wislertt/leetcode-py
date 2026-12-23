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
from helpers import assert_ways_to_build_rooms, run_ways_to_build_rooms
from solution import Solution

# %%
# Example test case
prev_room = [-1, 0, 0, 1, 2]
expected = 6

# %%
result = run_ways_to_build_rooms(Solution, prev_room)
result

# %%
assert_ways_to_build_rooms(result, expected)
