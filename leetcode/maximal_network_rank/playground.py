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
from helpers import assert_maximal_network_rank, run_maximal_network_rank
from solution import Solution

# %%
# Example test case
n = 4
roads = [[0, 1], [0, 3], [1, 2], [1, 3]]
expected = 4

# %%
result = run_maximal_network_rank(Solution, n, roads)
result

# %%
assert_maximal_network_rank(result, expected)
