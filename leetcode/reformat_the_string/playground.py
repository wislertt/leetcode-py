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
from helpers import assert_reformat, run_reformat
from solution import Solution

# %%
# Example test case
s = "a0b1c2"
expected = "0a1b2c"

# %%
result = run_reformat(Solution, s)
result

# %%
assert_reformat(result, s, expected)
