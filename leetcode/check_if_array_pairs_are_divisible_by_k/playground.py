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
from helpers import assert_can_arrange, run_can_arrange
from solution import Solution

# %%
# Example test case
arr = [1, 2, 3, 4, 5, 10, 6, 7, 8, 9]
k = 5
expected = True

# %%
result = run_can_arrange(Solution, arr, k)
result

# %%
assert_can_arrange(result, expected)
