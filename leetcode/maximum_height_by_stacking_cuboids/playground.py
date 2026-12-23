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
from helpers import assert_max_height, run_max_height
from solution import Solution

# %%
# Example test case
cuboids = [[50, 45, 20], [95, 37, 53], [45, 23, 12]]
expected = 190

# %%
result = run_max_height(Solution, cuboids)
result

# %%
assert_max_height(result, expected)
