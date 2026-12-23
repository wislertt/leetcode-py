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
from helpers import assert_average, run_average
from solution import Solution

# %%
# Example test case
salary = [4000, 3000, 1000, 2000]
expected = 2500.0

# %%
result = run_average(Solution, salary)
result

# %%
assert_average(result, expected)
