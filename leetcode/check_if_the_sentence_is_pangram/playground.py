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
from helpers import assert_check_if_pangram, run_check_if_pangram
from solution import Solution

# %%
# Example test case
sentence = "thequickbrownfoxjumpsoverthelazydog"
expected = True

# %%
result = run_check_if_pangram(Solution, sentence)
result

# %%
assert_check_if_pangram(result, expected)
