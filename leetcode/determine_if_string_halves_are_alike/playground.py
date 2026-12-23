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
from helpers import assert_halves_are_alike, run_halves_are_alike
from solution import Solution

# %%
# Example test case
s = "book"
expected = True

# %%
result = run_halves_are_alike(Solution, s)
result

# %%
assert_halves_are_alike(result, expected)
