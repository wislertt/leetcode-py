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
from helpers import assert_is_covered, run_is_covered
from solution import Solution

# %%
# Example test case
ranges = [[1, 2], [3, 4], [5, 6]]
left = 2
right = 5
expected = True

# %%
result = run_is_covered(Solution, ranges, left, right)
result

# %%
assert_is_covered(result, expected)
