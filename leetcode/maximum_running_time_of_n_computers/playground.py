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
from helpers import assert_max_run_time, run_max_run_time
from solution import Solution

# %%
# Example test case
n = 2
batteries = [3, 3, 3]
expected = 4

# %%
result = run_max_run_time(Solution, n, batteries)
result

# %%
assert_max_run_time(result, expected)
