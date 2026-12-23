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
from helpers import assert_largest_vals_from_labels, run_largest_vals_from_labels
from solution import Solution

# %%
# Example test case
values = [5, 4, 3, 2, 1]
labels = [1, 1, 2, 2, 3]
num_wanted = 3
use_limit = 1
expected = 9

# %%
result = run_largest_vals_from_labels(Solution, values, labels, num_wanted, use_limit)
result

# %%
assert_largest_vals_from_labels(result, expected)
