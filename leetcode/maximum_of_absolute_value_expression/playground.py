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
from helpers import assert_max_abs_val_expr, run_max_abs_val_expr
from solution import Solution

# %%
# Example test case
arr1 = [1, 2, 3, 4]
arr2 = [-1, 4, 5, 6]
expected = 13

# %%
result = run_max_abs_val_expr(Solution, arr1, arr2)
result

# %%
assert_max_abs_val_expr(result, expected)
