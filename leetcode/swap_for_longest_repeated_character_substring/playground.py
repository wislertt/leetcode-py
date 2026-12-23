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
from helpers import assert_max_rep_opt1, run_max_rep_opt1
from solution import Solution

# %%
# Example test case
text = "ababa"
expected = 3

# %%
result = run_max_rep_opt1(Solution, text)
result

# %%
assert_max_rep_opt1(result, expected)
