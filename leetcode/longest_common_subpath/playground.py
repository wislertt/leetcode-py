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
from helpers import assert_longest_common_subpath, run_longest_common_subpath
from solution import Solution

# %%
# Example test case
n = 5
paths = [[0, 1, 2, 3, 4], [2, 3, 4], [4, 0, 1, 2, 3]]
expected = 2

# %%
result = run_longest_common_subpath(Solution, n, paths)
result

# %%
assert_longest_common_subpath(result, expected)
