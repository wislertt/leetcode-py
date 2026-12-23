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
from helpers import assert_minimum_refill, run_minimum_refill
from solution import Solution

# %%
# Example test case
plants = [2, 2, 3, 3]
capacity_a = 5
capacity_b = 5
expected = 1

# %%
result = run_minimum_refill(Solution, plants, capacity_a, capacity_b)
result

# %%
assert_minimum_refill(result, expected)
