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
from helpers import assert_minimum_buckets, run_minimum_buckets
from solution import Solution

# %%
# Example test case
hamsters = "H..H"
expected = 2

# %%
result = run_minimum_buckets(Solution, hamsters)
result

# %%
assert_minimum_buckets(result, expected)
