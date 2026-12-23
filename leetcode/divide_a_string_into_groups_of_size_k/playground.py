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
from helpers import assert_divide_string, run_divide_string
from solution import Solution

# %%
# Example test case
s = "abcdefghij"
k = 3
fill = "x"
expected = ["abc", "def", "ghi", "jxx"]

# %%
result = run_divide_string(Solution, s, k, fill)
result

# %%
assert_divide_string(result, expected)
