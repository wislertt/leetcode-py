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
from helpers import assert_garden_no_adj, run_garden_no_adj
from solution import Solution

# %%
# Example test case
n = 3
paths = [[1, 2], [2, 3], [3, 1]]
expected = [1, 2, 3]

# %%
result = run_garden_no_adj(Solution, n, paths)
result

# %%
assert_garden_no_adj(result, expected, paths)
