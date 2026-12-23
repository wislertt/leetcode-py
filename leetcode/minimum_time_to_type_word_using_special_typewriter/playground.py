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
from helpers import assert_min_time_to_type, run_min_time_to_type
from solution import Solution

# %%
# Example test case
word = "abc"
expected = 5

# %%
result = run_min_time_to_type(Solution, word)
result

# %%
assert_min_time_to_type(result, expected)
