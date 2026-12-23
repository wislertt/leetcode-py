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
from helpers import assert_decode, run_decode
from solution import Solution

# %%
# Example test case
encoded = [1, 2, 3]
first = 1
expected = [1, 0, 2, 1]

# %%
result = run_decode(Solution, encoded, first)
result

# %%
assert_decode(result, expected)
