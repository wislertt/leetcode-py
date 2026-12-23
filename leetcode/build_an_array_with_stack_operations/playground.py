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
from helpers import assert_build_array, run_build_array
from solution import Solution

# %%
# Example test case
target = [1, 3]
n = 3
expected = ["Push", "Push", "Pop", "Push"]

# %%
result = run_build_array(Solution, target, n)
result

# %%
assert_build_array(result, expected, target, n)
