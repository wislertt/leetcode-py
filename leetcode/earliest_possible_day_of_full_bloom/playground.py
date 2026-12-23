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
from helpers import assert_earliest_full_bloom, run_earliest_full_bloom
from solution import Solution

# %%
# Example test case
plant_time = [1, 4, 3]
grow_time = [2, 3, 1]
expected = 9

# %%
result = run_earliest_full_bloom(Solution, plant_time, grow_time)
result

# %%
assert_earliest_full_bloom(result, expected)
