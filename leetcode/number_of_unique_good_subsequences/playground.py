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
from helpers import (
    assert_number_of_unique_good_subsequences,
    run_number_of_unique_good_subsequences,
)
from solution import Solution

# %%
# Example test case
binary = "101"
expected = 5

# %%
result = run_number_of_unique_good_subsequences(Solution, binary)
result

# %%
assert_number_of_unique_good_subsequences(result, expected)
