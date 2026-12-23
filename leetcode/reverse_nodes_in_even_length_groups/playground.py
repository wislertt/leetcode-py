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
from helpers import assert_reverse_even_length_groups, run_reverse_even_length_groups
from solution import Solution

# %%
# Example test case
head_vals = [5, 2, 6, 3, 9, 1, 7, 3, 8, 4]
expected_vals = [5, 6, 2, 3, 9, 1, 4, 8, 3, 7]

# %%
result = run_reverse_even_length_groups(Solution, head_vals)
result

# %%
assert_reverse_even_length_groups(result, expected_vals)
