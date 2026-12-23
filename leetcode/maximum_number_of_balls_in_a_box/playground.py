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
from helpers import assert_count_balls, run_count_balls
from solution import Solution

# %%
# Example test case
low_limit = 1
high_limit = 10
expected = 2

# %%
result = run_count_balls(Solution, low_limit, high_limit)
result

# %%
assert_count_balls(result, expected)
