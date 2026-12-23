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
from helpers import assert_is_transformable, run_is_transformable
from solution import Solution

# %%
# Example test case
s = "84532"
t = "34852"
expected = True

# %%
result = run_is_transformable(Solution, s, t)
result

# %%
assert_is_transformable(result, expected)
