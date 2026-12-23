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
from helpers import assert_min_build_time, run_min_build_time
from solution import Solution

# %%
# Example test case
blocks = [1, 2, 3]
split = 1
expected = 4

# %%
result = run_min_build_time(Solution, blocks, split)
result

# %%
assert_min_build_time(result, expected)
