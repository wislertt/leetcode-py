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
from helpers import assert_split_painting, run_split_painting
from solution import Solution

# %%
# Example test case
segments = [[1, 4, 5], [4, 7, 7], [1, 7, 9]]
expected = [[1, 4, 14], [4, 7, 16]]

# %%
result = run_split_painting(Solution, segments)
result

# %%
assert_split_painting(result, expected)
