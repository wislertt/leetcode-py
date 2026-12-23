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
from helpers import assert_decompress_rle_list, run_decompress_rle_list
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4]
expected = [2, 4, 4, 4]

# %%
result = run_decompress_rle_list(Solution, nums)
result

# %%
assert_decompress_rle_list(result, expected)
