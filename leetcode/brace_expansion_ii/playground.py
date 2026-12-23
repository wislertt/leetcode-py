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
from helpers import assert_brace_expansion_ii, run_brace_expansion_ii
from solution import Solution

# %%
# Example test case
expression = "{a,b}{c,{d,e}}"
expected = ["ac", "ad", "ae", "bc", "bd", "be"]

# %%
result = run_brace_expansion_ii(Solution, expression)
result

# %%
assert_brace_expansion_ii(result, expected)
