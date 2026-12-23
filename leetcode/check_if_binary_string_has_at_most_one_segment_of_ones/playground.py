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
from helpers import assert_check_ones_segment, run_check_ones_segment
from solution import Solution

# %%
# Example test case
s = "1001"
expected = False

# %%
result = run_check_ones_segment(Solution, s)
result

# %%
assert_check_ones_segment(result, expected)
