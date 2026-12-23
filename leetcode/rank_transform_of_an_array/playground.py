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
from helpers import assert_array_rank_transform, run_array_rank_transform
from solution import Solution

# %%
# Example test case
arr = [40, 10, 20, 30]
expected = [4, 1, 2, 3]

# %%
result = run_array_rank_transform(Solution, arr)
result

# %%
assert_array_rank_transform(result, expected)
