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
from helpers import assert_maximum_even_split, run_maximum_even_split
from solution import Solution

# %%
# Example test case
final_sum = 12
expected = [2, 4, 6]

# %%
result = run_maximum_even_split(Solution, final_sum)
result

# %%
assert_maximum_even_split(result, expected)
