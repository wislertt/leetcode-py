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
from helpers import assert_count_good_numbers, run_count_good_numbers
from solution import Solution

# %%
# Example test case
n = 4
expected = 400

# %%
result = run_count_good_numbers(Solution, n)
result

# %%
assert_count_good_numbers(result, expected)
