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
from helpers import assert_min_speed_on_time, run_min_speed_on_time
from solution import Solution

# %%
# Example test case
dist = [1, 3, 2]
hour = 2.7
expected = 3

# %%
result = run_min_speed_on_time(Solution, dist, hour)
result

# %%
assert_min_speed_on_time(result, expected)
