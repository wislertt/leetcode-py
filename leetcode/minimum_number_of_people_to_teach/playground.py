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
from helpers import assert_minimum_teachings, run_minimum_teachings
from solution import Solution

# %%
# Example test case
n = 2
languages = [[1], [2], [1, 2]]
friendships = [[1, 2], [1, 3], [2, 3]]
expected = 1

# %%
result = run_minimum_teachings(Solution, n, languages, friendships)
result

# %%
assert_minimum_teachings(result, expected)
