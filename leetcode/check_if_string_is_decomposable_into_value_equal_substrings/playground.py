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
from helpers import assert_is_decomposable, run_is_decomposable
from solution import Solution

# %%
# Example test case
s = "00011111222"
expected = True

# %%
result = run_is_decomposable(Solution, s)
result

# %%
assert_is_decomposable(result, expected)
