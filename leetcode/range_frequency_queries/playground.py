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
from helpers import assert_range_frequency_queries, run_range_frequency_queries
from solution import RangeFreqQuery

# %%
# Example test case
operations = ["RangeFreqQuery", "query", "query"]
inputs = [[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]], [1, 2, 4], [0, 11, 33]]
expected = [None, 1, 2]

# %%
result = run_range_frequency_queries(RangeFreqQuery, operations, inputs)
result

# %%
assert_range_frequency_queries(result, expected)
