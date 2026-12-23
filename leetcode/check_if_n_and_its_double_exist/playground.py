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
from helpers import assert_check_if_exist, run_check_if_exist
from solution import Solution

# %%
# Example test case
arr = [10, 2, 5, 3]
expected = True

# %%
result = run_check_if_exist(Solution, arr)
result

# %%
assert_check_if_exist(result, expected)
