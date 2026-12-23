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
from helpers import assert_recover_array, run_recover_array
from solution import Solution

# %%
# Example test case
n = 3
sums = [-3, -2, -1, 0, 0, 1, 2, 3]
expected = [1, 2, -3]

# %%
result = run_recover_array(Solution, n, sums)
result

# %%
assert_recover_array(result, expected)
