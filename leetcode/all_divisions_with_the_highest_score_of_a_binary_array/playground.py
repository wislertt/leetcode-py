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
from helpers import assert_max_score_indices, run_max_score_indices
from solution import Solution

# %%
# Example test case
nums = [0, 0, 1, 0]
expected = [2, 4]

# %%
result = run_max_score_indices(Solution, nums)
result

# %%
assert_max_score_indices(result, expected)
