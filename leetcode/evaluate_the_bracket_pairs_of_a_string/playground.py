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
from helpers import assert_evaluate, run_evaluate
from solution import Solution

# %%
# Example test case
s = "(name)is(age)yearsold"
knowledge = [["name", "bob"], ["age", "two"]]
expected = "bobistwoyearsold"

# %%
result = run_evaluate(Solution, s, knowledge)
result

# %%
assert_evaluate(result, expected)
