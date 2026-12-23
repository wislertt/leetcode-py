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
from helpers import assert_count_distinct, run_count_distinct
from solution import Solution

# %%
# Example test case
s = "aabbaba"
expected = 21

# %%
result = run_count_distinct(Solution, s)
result

# %%
assert_count_distinct(result, expected)
