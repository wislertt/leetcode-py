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
from helpers import assert_differ_by_one, run_differ_by_one
from solution import Solution

# %%
# Example test case
dict = ["abcd", "acbd", "aacd"]
expected = True

# %%
result = run_differ_by_one(Solution, dict)
result

# %%
assert_differ_by_one(result, expected)
