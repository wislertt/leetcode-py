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
from helpers import assert_longest_common_subsequence, run_longest_common_subsequence
from solution import Solution

# %%
# Example test case
arrays = [[1, 3, 4], [1, 4, 7, 9]]
expected = [1, 4]

# %%
result = run_longest_common_subsequence(Solution, arrays)
result

# %%
assert_longest_common_subsequence(result, expected)
