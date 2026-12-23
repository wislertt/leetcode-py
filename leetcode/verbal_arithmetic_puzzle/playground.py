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
from helpers import assert_is_solvable, run_is_solvable
from solution import Solution

# %%
# Example test case
words = ["SEND", "MORE"]
result = "MONEY"
expected = True

# %%
output = run_is_solvable(Solution, words, result)
output

# %%
assert_is_solvable(output, expected)
