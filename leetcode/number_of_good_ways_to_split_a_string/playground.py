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
from helpers import assert_num_splits, run_num_splits
from solution import Solution

# %%
# Example test case
s = "aacaba"
expected = 2

# %%
result = run_num_splits(Solution, s)
result

# %%
assert_num_splits(result, expected)
