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
from helpers import assert_min_number_of_semesters, run_min_number_of_semesters
from solution import Solution

# %%
# Example test case
n = 4
relations = [[2, 1], [3, 1], [1, 4]]
k = 2
expected = 3

# %%
result = run_min_number_of_semesters(Solution, n, relations, k)
result

# %%
assert_min_number_of_semesters(result, expected)
