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
from helpers import assert_are_occurrences_equal, run_are_occurrences_equal
from solution import Solution

# %%
# Example test case
s = "abacbc"
expected = True

# %%
result = run_are_occurrences_equal(Solution, s)
result

# %%
assert_are_occurrences_equal(result, expected)
