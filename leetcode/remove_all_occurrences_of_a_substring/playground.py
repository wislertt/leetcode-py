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
from helpers import assert_remove_occurrences, run_remove_occurrences
from solution import Solution

# %%
# Example test case
s = "daabcbaabcbc"
part = "abc"
expected = "dab"

# %%
result = run_remove_occurrences(Solution, s, part)
result

# %%
assert_remove_occurrences(result, expected)
