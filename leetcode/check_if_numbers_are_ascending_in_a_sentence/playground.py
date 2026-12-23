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
from helpers import assert_are_numbers_ascending, run_are_numbers_ascending
from solution import Solution

# %%
# Example test case
s = "1 box has 3 blue 4 red 6 green and 12 yellow marbles"
expected = True

# %%
result = run_are_numbers_ascending(Solution, s)
result

# %%
assert_are_numbers_ascending(result, expected)
