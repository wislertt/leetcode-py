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
from helpers import assert_meet_requirement, run_meet_requirement
from solution import Solution

# %%
# Example test case
n = 5
lights = [[0, 1], [2, 1], [3, 2]]
requirement = [0, 2, 1, 4, 1]
expected = 4

# %%
result = run_meet_requirement(Solution, n, lights, requirement)
result

# %%
assert_meet_requirement(result, expected)
