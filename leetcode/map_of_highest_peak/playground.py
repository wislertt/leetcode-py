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
from helpers import assert_highest_peak, run_highest_peak
from solution import Solution

# %%
# Example test case
is_water = [[0, 1], [0, 0]]
expected = [[1, 0], [2, 1]]

# %%
result = run_highest_peak(Solution, is_water)
result

# %%
assert_highest_peak(result, is_water, expected)
