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
from helpers import assert_min_taps, run_min_taps
from solution import Solution

# %%
# Example test case
n = 5
ranges = [3, 4, 1, 1, 0, 0]
expected = 1

# %%
result = run_min_taps(Solution, n, ranges)
result

# %%
assert_min_taps(result, expected)
