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
from helpers import assert_number_of_rounds, run_number_of_rounds
from solution import Solution

# %%
# Example test case
login_time = "09:31"
logout_time = "10:14"
expected = 1

# %%
result = run_number_of_rounds(Solution, login_time, logout_time)
result

# %%
assert_number_of_rounds(result, expected)
