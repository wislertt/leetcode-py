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
from helpers import assert_max_consecutive_answers, run_max_consecutive_answers
from solution import Solution

# %%
# Example test case
answer_key = "TTFF"
k = 2
expected = 4

# %%
result = run_max_consecutive_answers(Solution, answer_key, k)
result

# %%
assert_max_consecutive_answers(result, expected)
