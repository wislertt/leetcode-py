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
from helpers import assert_max_depth_after_split, run_max_depth_after_split
from solution import Solution

# %%
# Example test case
seq = "(()())"
expected_depth = 1

# %%
result = run_max_depth_after_split(Solution, seq)
result

# %%
assert_max_depth_after_split(result, seq, expected_depth)
