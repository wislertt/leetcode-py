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
from helpers import assert_process_queries, run_process_queries
from solution import Solution

# %%
# Example test case
queries = [3, 1, 2, 1]
m = 5
expected = [2, 1, 2, 1]

# %%
result = run_process_queries(Solution, queries, m)
result

# %%
assert_process_queries(result, expected)
