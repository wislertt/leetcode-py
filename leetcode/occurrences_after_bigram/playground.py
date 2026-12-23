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
from helpers import assert_find_ocurrences, run_find_ocurrences
from solution import Solution

# %%
# Example test case
text = "alice is a good girl she is a good student"
first = "a"
second = "good"
expected = ["girl", "student"]

# %%
result = run_find_ocurrences(Solution, text, first, second)
result

# %%
assert_find_ocurrences(result, expected)
