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
from helpers import assert_restore_array, run_restore_array
from solution import Solution

# %%
# Example test case
adjacent_pairs = [[2, 1], [3, 4], [3, 2]]
expected = [1, 2, 3, 4]

# %%
result = run_restore_array(Solution, adjacent_pairs)
result

# %%
assert_restore_array(result, expected)
