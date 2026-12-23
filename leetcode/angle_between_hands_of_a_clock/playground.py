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
from helpers import assert_angle_clock, run_angle_clock
from solution import Solution

# %%
# Example test case
hour = 12
minutes = 30
expected = 165

# %%
result = run_angle_clock(Solution, hour, minutes)
result

# %%
assert_angle_clock(result, expected)
