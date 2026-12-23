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
from helpers import assert_find_winners, run_find_winners
from solution import Solution

# %%
# Example test case
matches = [[1, 3], [2, 3], [3, 6], [5, 6], [5, 7], [4, 5], [4, 8], [4, 9], [10, 4], [10, 9]]
expected = [[1, 2, 10], [4, 5, 7, 8]]

# %%
result = run_find_winners(Solution, matches)
result

# %%
assert_find_winners(result, expected)
