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
from helpers import assert_maximum_score, run_maximum_score
from solution import Solution

# %%
# Example test case
a = 2
b = 4
c = 6
expected = 6

# %%
result = run_maximum_score(Solution, a, b, c)
result

# %%
assert_maximum_score(result, expected)
