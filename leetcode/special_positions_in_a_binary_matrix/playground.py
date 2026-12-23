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
from helpers import assert_num_special, run_num_special
from solution import Solution

# %%
# Example test case
mat = [[1, 0, 0], [0, 0, 1], [1, 0, 0]]
expected = 1

# %%
result = run_num_special(Solution, mat)
result

# %%
assert_num_special(result, expected)
