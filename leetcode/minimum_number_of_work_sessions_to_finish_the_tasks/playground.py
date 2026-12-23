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
from helpers import assert_min_sessions, run_min_sessions
from solution import Solution

# %%
# Example test case
tasks = [1, 2, 3]
session_time = 3
expected = 2

# %%
result = run_min_sessions(Solution, tasks, session_time)
result

# %%
assert_min_sessions(result, expected)
