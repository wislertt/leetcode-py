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
from helpers import assert_sum_scores, run_sum_scores
from solution import Solution

# %%
# Example test case
s = "babab"
expected = 9

# %%
result = run_sum_scores(Solution, s)
result

# %%
assert_sum_scores(result, expected)
