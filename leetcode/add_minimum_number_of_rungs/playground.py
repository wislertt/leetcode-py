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
from helpers import assert_add_rungs, run_add_rungs
from solution import Solution

# %%
# Example test case
rungs = [1, 3, 5, 10]
dist = 2
expected = 2

# %%
result = run_add_rungs(Solution, rungs, dist)
result

# %%
assert_add_rungs(result, expected)
