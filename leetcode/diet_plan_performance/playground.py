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
from helpers import assert_diet_plan_performance, run_diet_plan_performance
from solution import Solution

# %%
# Example test case
calories = [6, 5, 0, 0]
k = 2
lower = 1
upper = 5
expected = 0

# %%
result = run_diet_plan_performance(Solution, calories, k, lower, upper)
result

# %%
assert_diet_plan_performance(result, expected)
