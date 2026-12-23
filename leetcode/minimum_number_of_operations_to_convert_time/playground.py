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
from helpers import assert_convert_time, run_convert_time
from solution import Solution

# %%
# Example test case
current = "02:30"
correct = "04:35"
expected = 3

# %%
result = run_convert_time(Solution, current, correct)
result

# %%
assert_convert_time(result, expected)
