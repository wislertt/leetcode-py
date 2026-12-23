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
from helpers import assert_find_original_array, run_find_original_array
from solution import Solution

# %%
# Example test case
changed = [1, 3, 4, 2, 6, 8]
expected = [1, 3, 4]

# %%
result = run_find_original_array(Solution, changed)
result

# %%
assert_find_original_array(result, expected)
