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
from helpers import assert_good_days_to_rob_bank, run_good_days_to_rob_bank
from solution import Solution

# %%
# Example test case
security = [5, 3, 3, 3, 5, 6, 2]
time = 2
expected = [2, 3]

# %%
result = run_good_days_to_rob_bank(Solution, security, time)
result

# %%
assert_good_days_to_rob_bank(result, expected)
