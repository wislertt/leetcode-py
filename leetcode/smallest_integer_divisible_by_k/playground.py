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
from helpers import assert_smallest_repunit_div_by_k, run_smallest_repunit_div_by_k
from solution import Solution

# %%
# Example test case
k = 3
expected = 3

# %%
result = run_smallest_repunit_div_by_k(Solution, k)
result

# %%
assert_smallest_repunit_div_by_k(result, expected)
