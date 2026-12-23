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
from helpers import assert_freq_alphabets, run_freq_alphabets
from solution import Solution

# %%
# Example test case
s = "10#11#12"
expected = "jkab"

# %%
result = run_freq_alphabets(Solution, s)
result

# %%
assert_freq_alphabets(result, expected)
