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
from helpers import assert_critical_connections, run_critical_connections
from solution import Solution

# %%
# Example test case
n = 4
connections = [[0, 1], [1, 2], [2, 0], [1, 3]]
expected = [[1, 3]]

# %%
result = run_critical_connections(Solution, n, connections)
result

# %%
assert_critical_connections(result, expected)
