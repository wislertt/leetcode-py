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
from helpers import assert_prefixes_div_by5, run_prefixes_div_by5
from solution import Solution

# %%
# Example test case
nums = [0, 1, 1]
expected = [True, False, False]

# %%
result = run_prefixes_div_by5(Solution, nums)
result

# %%
assert_prefixes_div_by5(result, expected)
