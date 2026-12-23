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
from helpers import assert_balanced_string_split, run_balanced_string_split
from solution import Solution

# %%
# Example test case
s = "RLRRLLRLRL"
expected = 4

# %%
result = run_balanced_string_split(Solution, s)
result

# %%
assert_balanced_string_split(result, expected)
