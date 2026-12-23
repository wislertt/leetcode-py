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
from helpers import assert_min_partitions, run_min_partitions
from solution import Solution

# %%
# Example test case
n = "32"
expected = 3

# %%
result = run_min_partitions(Solution, n)
result

# %%
assert_min_partitions(result, expected)
