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
from helpers import assert_prev_perm_opt1, run_prev_perm_opt1
from solution import Solution

# %%
# Example test case
arr = [3, 2, 1]
expected = [3, 1, 2]

# %%
result = run_prev_perm_opt1(Solution, arr)
result

# %%
assert_prev_perm_opt1(result, expected)
