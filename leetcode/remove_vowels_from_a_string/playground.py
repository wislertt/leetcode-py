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
from helpers import assert_remove_vowels, run_remove_vowels
from solution import Solution

# %%
# Example test case
s = "leetcodeisacommunityforcoders"
expected = "ltcdscmmntyfrcdrs"

# %%
result = run_remove_vowels(Solution, s)
result

# %%
assert_remove_vowels(result, expected)
