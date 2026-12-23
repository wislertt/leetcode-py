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
from helpers import assert_max_freq, run_max_freq
from solution import Solution

# %%
# Example test case
s = "aababcaab"
max_letters = 2
min_size = 3
max_size = 4
expected = 2

# %%
result = run_max_freq(Solution, s, max_letters, min_size, max_size)
result

# %%
assert_max_freq(result, expected)
