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
from helpers import assert_min_steps, run_min_steps
from solution import Solution

# %%
# Example test case
s = "bab"
t = "aba"
expected = 1

# %%
result = run_min_steps(Solution, s, t)
result

# %%
assert_min_steps(result, expected)
