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
from helpers import assert_minimum_distance, run_minimum_distance
from solution import Solution

# %%
# Example test case
word = "CAKE"
expected = 3

# %%
result = run_minimum_distance(Solution, word)
result

# %%
assert_minimum_distance(result, expected)
