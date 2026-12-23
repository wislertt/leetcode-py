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
from helpers import assert_count_homogenous, run_count_homogenous
from solution import Solution

# %%
# Example test case
s = "abbcccaa"
expected = 13

# %%
result = run_count_homogenous(Solution, s)
result

# %%
assert_count_homogenous(result, expected)
