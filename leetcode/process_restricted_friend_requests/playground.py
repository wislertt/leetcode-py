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
from helpers import assert_friend_requests, run_friend_requests
from solution import Solution

# %%
# Example test case
n = 3
restrictions = [[0, 1]]
requests = [[0, 2], [2, 1]]
expected = [True, False]

# %%
result = run_friend_requests(Solution, n, restrictions, requests)
result

# %%
assert_friend_requests(result, expected)
