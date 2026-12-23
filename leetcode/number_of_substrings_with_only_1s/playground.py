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
from helpers import assert_num_sub, run_num_sub
from solution import Solution

# %%
# Example test case
s = "0110111"
expected = 9

# %%
result = run_num_sub(Solution, s)
result

# %%
assert_num_sub(result, expected)
