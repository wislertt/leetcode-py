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
from helpers import assert_find_distance, run_find_distance
from solution import Solution

# %%
# Example test case
root_list = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
p = 5
q = 0
expected = 3

# %%
result = run_find_distance(Solution, root_list, p, q)
result

# %%
assert_find_distance(result, expected)
