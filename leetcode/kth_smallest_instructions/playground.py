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
from helpers import assert_kth_smallest_path, run_kth_smallest_path
from solution import Solution

# %%
# Example test case
destination = [2, 3]
k = 1
expected = "HHHVV"

# %%
result = run_kth_smallest_path(Solution, destination, k)
result

# %%
assert_kth_smallest_path(result, expected)
