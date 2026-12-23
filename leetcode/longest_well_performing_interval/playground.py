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
from helpers import assert_longest_wpi, run_longest_wpi
from solution import Solution

# %%
# Example test case
hours = [9, 9, 6, 0, 6, 6, 9]
expected = 3

# %%
result = run_longest_wpi(Solution, hours)
result

# %%
assert_longest_wpi(result, expected)
