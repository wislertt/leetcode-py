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
from helpers import assert_cells_in_range, run_cells_in_range
from solution import Solution

# %%
# Example test case
s = "K1:L2"
expected = ["K1", "K2", "L1", "L2"]

# %%
result = run_cells_in_range(Solution, s)
result

# %%
assert_cells_in_range(result, expected)
