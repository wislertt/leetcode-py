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
from helpers import assert_dining_philosophers, run_dining_philosophers
from solution import DiningPhilosophers

# %%
# Example test case
n = 1
expected = 25

# %%
result = run_dining_philosophers(DiningPhilosophers, n)
result

# %%
assert_dining_philosophers(result, expected)
