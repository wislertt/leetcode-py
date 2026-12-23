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
from helpers import assert_get_maximum_generated, run_get_maximum_generated
from solution import Solution

# %%
# Example test case
n = 7
expected = 3

# %%
result = run_get_maximum_generated(Solution, n)
result

# %%
assert_get_maximum_generated(result, expected)
