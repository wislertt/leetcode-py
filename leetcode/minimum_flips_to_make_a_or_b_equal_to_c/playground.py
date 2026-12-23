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
from helpers import assert_min_flips, run_min_flips
from solution import Solution

# %%
# Example test case
a = 2
b = 6
c = 5
expected = 3

# %%
result = run_min_flips(Solution, a, b, c)
result

# %%
assert_min_flips(result, expected)
