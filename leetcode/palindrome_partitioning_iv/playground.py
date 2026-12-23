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
from helpers import assert_check_partitioning, run_check_partitioning
from solution import Solution

# %%
# Example test case
s = "abcbdd"
expected = True

# %%
result = run_check_partitioning(Solution, s)
result

# %%
assert_check_partitioning(result, expected)
