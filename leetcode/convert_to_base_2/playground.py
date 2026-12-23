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
from helpers import assert_base_neg2, run_base_neg2
from solution import Solution

# %%
# Example test case
n = 2
expected = "110"

# %%
result = run_base_neg2(Solution, n)
result

# %%
assert_base_neg2(result, expected)
