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
from helpers import assert_number_of_weak_characters, run_number_of_weak_characters
from solution import Solution

# %%
# Example test case
properties = [[1, 5], [10, 4], [4, 3]]
expected = 1

# %%
result = run_number_of_weak_characters(Solution, properties)
result

# %%
assert_number_of_weak_characters(result, expected)
