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
from helpers import assert_add_poly, run_add_poly
from solution import Solution

# %%
# Example test case (each term is [coefficient, power])
poly1 = [[2, 2], [4, 1], [3, 0]]
poly2 = [[3, 2], [-4, 1], [-1, 0]]
expected = [[5, 2], [2, 0]]

# %%
result = run_add_poly(Solution, poly1, poly2)
result

# %%
assert_add_poly(result, expected)
