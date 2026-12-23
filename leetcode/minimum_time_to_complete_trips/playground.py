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
from helpers import assert_minimum_time, run_minimum_time
from solution import Solution

# %%
# Example test case
time = [1, 2, 3]
total_trips = 5
expected = 3

# %%
result = run_minimum_time(Solution, time, total_trips)
result

# %%
assert_minimum_time(result, expected)
