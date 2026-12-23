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
from helpers import assert_rearrange_barcodes, run_rearrange_barcodes
from solution import Solution

# %%
# Example test case
barcodes = [1, 1, 1, 2, 2, 2]
expected = [2, 1, 2, 1, 2, 1]

# %%
result = run_rearrange_barcodes(Solution, barcodes)
result

# %%
assert_rearrange_barcodes(result, expected)
