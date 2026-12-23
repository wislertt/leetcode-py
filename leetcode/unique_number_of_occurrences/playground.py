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
from helpers import assert_unique_occurrences, run_unique_occurrences
from solution import Solution

# %%
# Example test case
arr = [1, 2, 2, 1, 1, 3]
expected = True

# %%
result = run_unique_occurrences(Solution, arr)
result

# %%
assert_unique_occurrences(result, expected)
