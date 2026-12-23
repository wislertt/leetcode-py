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
from helpers import assert_query_string, run_query_string
from solution import Solution

# %%
# Example test case
s = "0110"
n = 3
expected = True

# %%
result = run_query_string(Solution, s, n)
result

# %%
assert_query_string(result, expected)
