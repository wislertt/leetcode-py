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
from helpers import assert_number_of_clean_rooms, run_number_of_clean_rooms
from solution import Solution

# %%
# Example test case
room = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]
expected = 7

# %%
result = run_number_of_clean_rooms(Solution, room)
result

# %%
assert_number_of_clean_rooms(result, expected)
