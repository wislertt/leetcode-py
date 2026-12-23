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
from helpers import assert_count_collisions, run_count_collisions
from solution import Solution

# %%
# Example test case
directions = "RLRSLL"
expected = 5

# %%
result = run_count_collisions(Solution, directions)
result

# %%
assert_count_collisions(result, expected)
