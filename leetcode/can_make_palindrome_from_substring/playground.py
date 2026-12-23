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
from helpers import assert_can_make_pali_queries, run_can_make_pali_queries
from solution import Solution

# %%
# Example test case
s = "abcda"
queries = [[3, 3, 0], [1, 2, 0], [0, 3, 1], [0, 3, 2], [0, 4, 1]]
expected = [True, False, False, True, True]

# %%
result = run_can_make_pali_queries(Solution, s, queries)
result

# %%
assert_can_make_pali_queries(result, expected)
