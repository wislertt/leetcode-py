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
from helpers import assert_can_make_arithmetic_progression, run_can_make_arithmetic_progression
from solution import Solution

# %%
# Example test case
arr = [3, 5, 1]
expected = True

# %%
result = run_can_make_arithmetic_progression(Solution, arr)
result

# %%
assert_can_make_arithmetic_progression(result, expected)
