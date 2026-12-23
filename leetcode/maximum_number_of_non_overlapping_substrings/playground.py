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
from helpers import assert_max_num_of_substrings, run_max_num_of_substrings
from solution import Solution

# %%
# Example test case
s = "adefaddaccc"
expected = ["e", "f", "ccc"]

# %%
result = run_max_num_of_substrings(Solution, s)
result

# %%
assert_max_num_of_substrings(result, expected)
