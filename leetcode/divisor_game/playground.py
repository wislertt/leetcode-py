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
from helpers import assert_divisor_game, run_divisor_game
from solution import Solution

# %%
# Example test case
n = 2
expected = True

# %%
result = run_divisor_game(Solution, n)
result

# %%
assert_divisor_game(result, expected)
