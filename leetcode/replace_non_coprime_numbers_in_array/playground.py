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
from helpers import assert_replace_non_coprimes, run_replace_non_coprimes
from solution import Solution

# %%
# Example test case
nums = [6, 4, 3, 2, 7, 6, 2]
expected = [12, 7, 6]

# %%
result = run_replace_non_coprimes(Solution, nums)
result

# %%
assert_replace_non_coprimes(result, expected)
