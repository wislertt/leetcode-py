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
from helpers import assert_is_prefix_string, run_is_prefix_string
from solution import Solution

# %%
# Example test case
s = "iloveleetcode"
words = ["i", "love", "leetcode", "apples"]
expected = True

# %%
result = run_is_prefix_string(Solution, s, words)
result

# %%
assert_is_prefix_string(result, expected)
