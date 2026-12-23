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
from helpers import assert_maximum_subsequence_count, run_maximum_subsequence_count
from solution import Solution

# %%
# Example test case
text = "abdcdbc"
pattern = "ac"
expected = 4

# %%
result = run_maximum_subsequence_count(Solution, text, pattern)
result

# %%
assert_maximum_subsequence_count(result, expected)
