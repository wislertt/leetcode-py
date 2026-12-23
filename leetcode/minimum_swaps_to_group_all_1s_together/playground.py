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
from helpers import assert_min_swaps, run_min_swaps
from solution import Solution

# %%
# Example test case
data = [1, 0, 1, 0, 1]
expected = 1

# %%
result = run_min_swaps(Solution, data)
result

# %%
assert_min_swaps(result, expected)
