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
from helpers import assert_count_largest_group, run_count_largest_group
from solution import Solution

# %%
# Example test case
n = 13
expected = 4

# %%
result = run_count_largest_group(Solution, n)
result

# %%
assert_count_largest_group(result, expected)
