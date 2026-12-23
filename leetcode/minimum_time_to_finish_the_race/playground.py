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
from helpers import assert_minimum_finish_time, run_minimum_finish_time
from solution import Solution

# %%
# Example test case
tires = [[2, 3], [3, 4]]
change_time = 5
num_laps = 4
expected = 21

# %%
result = run_minimum_finish_time(Solution, tires, change_time, num_laps)
result

# %%
assert_minimum_finish_time(result, expected)
