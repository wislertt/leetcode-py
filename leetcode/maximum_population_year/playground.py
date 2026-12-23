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
from helpers import assert_maximum_population, run_maximum_population
from solution import Solution

# %%
# Example test case
logs = [[1993, 1999], [2000, 2010]]
expected = 1993

# %%
result = run_maximum_population(Solution, logs)
result

# %%
assert_maximum_population(result, expected)
