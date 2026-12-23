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
from helpers import assert_encode, run_encode
from solution import Solution

# %%
# Example test case
num = 23
expected = "1000"

# %%
result = run_encode(Solution, num)
result

# %%
assert_encode(result, expected)
