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
from helpers import assert_largest_altitude, run_largest_altitude
from solution import Solution

# %%
# Example test case
gain = [-5, 1, 5, 0, -7]
expected = 1

# %%
result = run_largest_altitude(Solution, gain)
result

# %%
assert_largest_altitude(result, expected)
