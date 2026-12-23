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
from helpers import assert_busiest_servers, run_busiest_servers
from solution import Solution

# %%
# Example test case
k = 3
arrival = [1, 2, 3, 4, 5]
load = [5, 2, 3, 3, 3]
expected = [1]

# %%
result = run_busiest_servers(Solution, k, arrival, load)
result

# %%
assert_busiest_servers(result, expected)
