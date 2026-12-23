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
from helpers import assert_min_set_size, run_min_set_size
from solution import Solution

# %%
# Example test case
arr = [3, 3, 3, 3, 5, 5, 5, 2, 2, 7]
expected = 2

# %%
result = run_min_set_size(Solution, arr)
result

# %%
assert_min_set_size(result, expected)
