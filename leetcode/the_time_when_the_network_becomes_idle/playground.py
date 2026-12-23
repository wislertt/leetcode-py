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
from helpers import assert_network_becomes_idle, run_network_becomes_idle
from solution import Solution

# %%
# Example test case
edges = [[0, 1], [1, 2]]
patience = [0, 2, 1]
expected = 8

# %%
result = run_network_becomes_idle(Solution, edges, patience)
result

# %%
assert_network_becomes_idle(result, expected)
