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
from helpers import assert_second_highest, run_second_highest
from solution import Solution

# %%
# Example test case
s = "dfa12321afd"
expected = 2

# %%
result = run_second_highest(Solution, s)
result

# %%
assert_second_highest(result, expected)
