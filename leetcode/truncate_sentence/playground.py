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
from helpers import assert_truncate_sentence, run_truncate_sentence
from solution import Solution

# %%
# Example test case
s = "Hello how are you Contestant"
k = 4
expected = "Hello how are you"

# %%
result = run_truncate_sentence(Solution, s, k)
result

# %%
assert_truncate_sentence(result, expected)
