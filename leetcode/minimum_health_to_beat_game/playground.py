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
from helpers import assert_minimum_health, run_minimum_health
from solution import Solution

# %%
# Example test case
damage = [2, 7, 4, 3]
armor = 4
expected = 13

# %%
result = run_minimum_health(Solution, damage, armor)
result

# %%
assert_minimum_health(result, expected)
