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
from helpers import assert_get_lucky, run_get_lucky
from solution import Solution

# %%
# Example test case
s = "iiii"
k = 1
expected = 36

# %%
result = run_get_lucky(Solution, s, k)
result

# %%
assert_get_lucky(result, expected)
