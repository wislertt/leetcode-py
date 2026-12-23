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
from helpers import assert_first_day_been_in_all_rooms, run_first_day_been_in_all_rooms
from solution import Solution

# %%
# Example test case
next_visit = [0, 0]
expected = 2

# %%
result = run_first_day_been_in_all_rooms(Solution, next_visit)
result

# %%
assert_first_day_been_in_all_rooms(result, expected)
