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
from helpers import assert_people_indexes, run_people_indexes
from solution import Solution

# %%
# Example test case
favorite_companies = [
    ["leetcode", "google", "facebook"],
    ["google", "microsoft"],
    ["google", "facebook"],
    ["google"],
    ["amazon"],
]
expected = [0, 1, 4]

# %%
result = run_people_indexes(Solution, favorite_companies)
result

# %%
assert_people_indexes(result, expected)
