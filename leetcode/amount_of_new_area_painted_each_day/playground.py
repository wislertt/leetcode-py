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
from helpers import assert_amount_painted, run_amount_painted
from solution import Solution

# %%
# Example test case
paint = [[1, 4], [4, 7], [5, 8]]
expected = [3, 3, 1]

# %%
result = run_amount_painted(Solution, paint)
result

# %%
assert_amount_painted(result, expected)
