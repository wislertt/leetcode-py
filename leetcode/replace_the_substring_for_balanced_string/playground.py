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
from helpers import assert_balanced_string, run_balanced_string
from solution import Solution

# %%
# Example test case
s = "QQWE"
expected = 1

# %%
result = run_balanced_string(Solution, s)
result

# %%
assert_balanced_string(result, expected)
