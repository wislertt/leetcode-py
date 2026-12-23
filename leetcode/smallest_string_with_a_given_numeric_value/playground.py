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
from helpers import assert_get_smallest_string, run_get_smallest_string
from solution import Solution

# %%
# Example test case
n = 3
k = 27
expected = "aay"

# %%
result = run_get_smallest_string(Solution, n, k)
result

# %%
assert_get_smallest_string(result, expected)
