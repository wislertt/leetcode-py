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
from helpers import assert_max_task_assign, run_max_task_assign
from solution import Solution

# %%
# Example test case
tasks = [3, 2, 1]
workers = [0, 3, 3]
pills = 1
strength = 1
expected = 3

# %%
result = run_max_task_assign(Solution, tasks, workers, pills, strength)
result

# %%
assert_max_task_assign(result, expected)
