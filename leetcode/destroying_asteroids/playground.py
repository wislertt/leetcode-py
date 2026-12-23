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
from helpers import assert_asteroids_destroyed, run_asteroids_destroyed
from solution import Solution

# %%
# Example test case
mass = 10
asteroids = [3, 9, 19, 5, 21]
expected = True

# %%
result = run_asteroids_destroyed(Solution, mass, asteroids)
result

# %%
assert_asteroids_destroyed(result, expected)
