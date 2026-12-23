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
from helpers import assert_minimum_time_required, run_minimum_time_required
from solution import Solution

# %%
# Example test case
jobs = [1, 2, 4, 7, 8]
k = 2
expected = 11

# %%
result = run_minimum_time_required(Solution, jobs, k)
result

# %%
assert_minimum_time_required(result, expected)
