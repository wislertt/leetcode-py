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
from helpers import assert_count_good_rectangles, run_count_good_rectangles
from solution import Solution

# %%
# Example test case
rectangles = [[5, 8], [3, 9], [5, 12], [16, 5]]
expected = 3

# %%
result = run_count_good_rectangles(Solution, rectangles)
result

# %%
assert_count_good_rectangles(result, expected)
