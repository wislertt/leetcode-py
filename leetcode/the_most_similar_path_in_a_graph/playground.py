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
from helpers import assert_most_similar, run_most_similar
from solution import Solution

# %%
# Example test case
n = 5
roads = [[0, 2], [0, 3], [1, 2], [1, 3], [1, 4], [2, 4]]
names = ["ATL", "PEK", "LAX", "DXB", "HND"]
target_path = ["ATL", "DXB", "HND", "LAX"]
expected = [0, 2, 4, 2]

# %%
result = run_most_similar(Solution, n, roads, names, target_path)
result

# %%
assert_most_similar(result, n, roads, names, target_path, expected)
