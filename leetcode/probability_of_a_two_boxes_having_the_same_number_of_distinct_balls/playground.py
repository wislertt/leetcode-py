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
from helpers import assert_get_probability, run_get_probability
from solution import Solution

# %%
# Example test case
balls = [2, 1, 1]
expected = 0.66667

# %%
result = run_get_probability(Solution, balls)
result

# %%
assert_get_probability(result, expected)
