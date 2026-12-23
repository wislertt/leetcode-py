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
from helpers import assert_maximum_requests, run_maximum_requests
from solution import Solution

# %%
# Example test case
n = 5
requests = [[0, 1], [1, 0], [0, 1], [1, 2], [2, 0], [3, 4]]
expected = 5

# %%
result = run_maximum_requests(Solution, n, requests)
result

# %%
assert_maximum_requests(result, expected)
