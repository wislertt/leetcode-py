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
from helpers import assert_num_dup_digits_at_most_n, run_num_dup_digits_at_most_n
from solution import Solution

# %%
# Example test case
n = 20
expected = 1

# %%
result = run_num_dup_digits_at_most_n(Solution, n)
result

# %%
assert_num_dup_digits_at_most_n(result, expected)
