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
from helpers import assert_num_pairs_divisible_by_60, run_num_pairs_divisible_by_60
from solution import Solution

# %%
# Example test case
time = [30, 20, 150, 100, 40]
expected = 3

# %%
result = run_num_pairs_divisible_by_60(Solution, time)
result

# %%
assert_num_pairs_divisible_by_60(result, expected)
