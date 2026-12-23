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
from helpers import assert_is_possible, run_is_possible
from solution import Solution

# %%
# Example test case
target = [9, 3, 5]
expected = True

# %%
result = run_is_possible(Solution, target)
result

# %%
assert_is_possible(result, expected)
