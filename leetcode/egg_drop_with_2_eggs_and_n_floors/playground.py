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
from helpers import assert_two_egg_drop, run_two_egg_drop
from solution import Solution

# %%
# Example test case
n = 100
expected = 14

# %%
result = run_two_egg_drop(Solution, n)
result

# %%
assert_two_egg_drop(result, expected)
