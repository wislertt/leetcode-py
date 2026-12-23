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
from helpers import assert_num_smaller_by_frequency, run_num_smaller_by_frequency
from solution import Solution

# %%
# Example test case
queries = ["bbb", "cc"]
words = ["a", "aa", "aaa", "aaaa"]
expected = [1, 2]

# %%
result = run_num_smaller_by_frequency(Solution, queries, words)
result

# %%
assert_num_smaller_by_frequency(result, expected)
