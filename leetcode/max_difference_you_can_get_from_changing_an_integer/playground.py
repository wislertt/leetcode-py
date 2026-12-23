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
from helpers import assert_max_diff, run_max_diff
from solution import Solution

# %%
# Example test case
num = 555
expected = 888

# %%
result = run_max_diff(Solution, num)
result

# %%
assert_max_diff(result, expected)
