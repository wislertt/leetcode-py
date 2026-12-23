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
from helpers import assert_num_times_all_blue, run_num_times_all_blue
from solution import Solution

# %%
# Example test case
flips = [3, 2, 4, 1, 5]
expected = 2

# %%
result = run_num_times_all_blue(Solution, flips)
result

# %%
assert_num_times_all_blue(result, expected)
