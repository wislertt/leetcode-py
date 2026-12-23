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
from helpers import assert_minimum_removal, run_minimum_removal
from solution import Solution

# %%
# Example test case
beans = [4, 1, 6, 5]
expected = 4

# %%
result = run_minimum_removal(Solution, beans)
result

# %%
assert_minimum_removal(result, expected)
