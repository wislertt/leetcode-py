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
from helpers import assert_finding_users_active_minutes, run_finding_users_active_minutes
from solution import Solution

# %%
# Example test case
logs = [[0, 5], [1, 2], [0, 2], [0, 5], [1, 3]]
k = 5
expected = [0, 2, 0, 0, 0]

# %%
result = run_finding_users_active_minutes(Solution, logs, k)
result

# %%
assert_finding_users_active_minutes(result, expected)
