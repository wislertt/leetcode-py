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
from helpers import assert_score_of_students, run_score_of_students
from solution import Solution

# %%
# Example test case
s = "7+3*1*2"
answers = [20, 13, 42]
expected = 7

# %%
result = run_score_of_students(Solution, s, answers)
result

# %%
assert_score_of_students(result, expected)
