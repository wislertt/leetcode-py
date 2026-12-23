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
from helpers import assert_most_visited, run_most_visited
from solution import Solution

# %%
# Example test case
n = 4
rounds = [1, 3, 1, 2]
expected = [1, 2]

# %%
result = run_most_visited(Solution, n, rounds)
result

# %%
assert_most_visited(result, expected)
