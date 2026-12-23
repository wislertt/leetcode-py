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
from helpers import assert_minimum_effort, run_minimum_effort
from solution import Solution

# %%
# Example test case
tasks = [[1, 2], [2, 4], [4, 8]]
expected = 8

# %%
result = run_minimum_effort(Solution, tasks)
result

# %%
assert_minimum_effort(result, expected)
