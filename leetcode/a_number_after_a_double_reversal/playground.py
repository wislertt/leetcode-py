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
from helpers import assert_is_same_after_reversals, run_is_same_after_reversals
from solution import Solution

# %%
# Example test case
num = 526
expected = True

# %%
result = run_is_same_after_reversals(Solution, num)
result

# %%
assert_is_same_after_reversals(result, expected)
