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
from helpers import assert_maximum_bob_points, run_maximum_bob_points
from solution import Solution

# %%
# Example test case
num_arrows = 9
alice_arrows = [1, 1, 0, 1, 0, 0, 2, 1, 0, 1, 2, 0]
expected = [0, 0, 0, 0, 1, 1, 0, 0, 1, 2, 3, 1]

# %%
result = run_maximum_bob_points(Solution, num_arrows, alice_arrows)
result

# %%
assert_maximum_bob_points(result, num_arrows, alice_arrows, expected)
