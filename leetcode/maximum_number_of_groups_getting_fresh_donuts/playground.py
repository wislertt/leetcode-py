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
from helpers import assert_max_happy_groups, run_max_happy_groups
from solution import Solution

# %%
# Example test case
batch_size = 3
groups = [1, 2, 3, 4, 5, 6]
expected = 4

# %%
result = run_max_happy_groups(Solution, batch_size, groups)
result

# %%
assert_max_happy_groups(result, expected)
