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
from helpers import assert_min_skips, run_min_skips
from solution import Solution

# %%
# Example test case
dist = [1, 3, 2]
speed = 4
hours_before = 2
expected = 1

# %%
result = run_min_skips(Solution, dist, speed, hours_before)
result

# %%
assert_min_skips(result, expected)
