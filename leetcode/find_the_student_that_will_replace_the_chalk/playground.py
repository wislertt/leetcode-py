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
from helpers import assert_chalk_replacer, run_chalk_replacer
from solution import Solution

# %%
# Example test case
chalk = [5, 1, 5]
k = 22
expected = 0

# %%
result = run_chalk_replacer(Solution, chalk, k)
result

# %%
assert_chalk_replacer(result, expected)
