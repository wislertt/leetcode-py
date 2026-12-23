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
from helpers import assert_is_three, run_is_three
from solution import Solution

# %%
# Example test case
n = 4
expected = True

# %%
result = run_is_three(Solution, n)
result

# %%
assert_is_three(result, expected)
