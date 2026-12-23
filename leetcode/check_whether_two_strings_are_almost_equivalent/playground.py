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
from helpers import assert_check_almost_equivalent, run_check_almost_equivalent
from solution import Solution

# %%
# Example test case
word1 = "aaaa"
word2 = "bccb"
expected = False

# %%
result = run_check_almost_equivalent(Solution, word1, word2)
result

# %%
assert_check_almost_equivalent(result, expected)
