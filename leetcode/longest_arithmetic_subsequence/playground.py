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
from helpers import assert_longest_arith_seq_length, run_longest_arith_seq_length
from solution import Solution

# %%
# Example test case
nums = [3, 6, 9, 12]
expected = 4

# %%
result = run_longest_arith_seq_length(Solution, nums)
result

# %%
assert_longest_arith_seq_length(result, expected)
