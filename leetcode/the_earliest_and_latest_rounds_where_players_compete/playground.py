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
from helpers import assert_earliest_and_latest, run_earliest_and_latest
from solution import Solution

# %%
# Example test case
n = 11
first_player = 2
second_player = 4
expected = [3, 4]

# %%
result = run_earliest_and_latest(Solution, n, first_player, second_player)
result

# %%
assert_earliest_and_latest(result, expected)
