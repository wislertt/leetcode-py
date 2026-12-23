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
from helpers import assert_smallest_string_with_swaps, run_smallest_string_with_swaps
from solution import Solution

# %%
# Example test case
s = "dcab"
pairs = [[0, 3], [1, 2]]
expected = "bacd"

# %%
result = run_smallest_string_with_swaps(Solution, s, pairs)
result

# %%
assert_smallest_string_with_swaps(result, expected)
