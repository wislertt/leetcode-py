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
from helpers import assert_make_connected, run_make_connected
from solution import Solution

# %%
# Example test case
n = 4
connections = [[0, 1], [0, 2], [1, 2]]
expected = 1

# %%
result = run_make_connected(Solution, n, connections)
result

# %%
assert_make_connected(result, expected)
