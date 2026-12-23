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
from helpers import assert_maximum_time, run_maximum_time
from solution import Solution

# %%
# Example test case
time = "2?:?0"
expected = "23:50"

# %%
result = run_maximum_time(Solution, time)
result

# %%
assert_maximum_time(result, expected)
