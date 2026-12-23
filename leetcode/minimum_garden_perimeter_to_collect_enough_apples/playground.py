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
from helpers import assert_minimum_perimeter, run_minimum_perimeter
from solution import Solution

# %%
# Example test case
needed_apples = 13
expected = 16

# %%
result = run_minimum_perimeter(Solution, needed_apples)
result

# %%
assert_minimum_perimeter(result, expected)
