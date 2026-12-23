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
from helpers import assert_die_simulator, run_die_simulator
from solution import Solution

# %%
# Example test case
n = 2
roll_max = [1, 1, 2, 2, 2, 3]
expected = 34

# %%
result = run_die_simulator(Solution, n, roll_max)
result

# %%
assert_die_simulator(result, expected)
