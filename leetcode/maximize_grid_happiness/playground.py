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
from helpers import assert_get_max_grid_happiness, run_get_max_grid_happiness
from solution import Solution

# %%
# Example test case
m = 2
n = 3
introverts_count = 1
extroverts_count = 2
expected = 240

# %%
result = run_get_max_grid_happiness(Solution, m, n, introverts_count, extroverts_count)
result

# %%
assert_get_max_grid_happiness(result, expected)
