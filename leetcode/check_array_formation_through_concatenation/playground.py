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
from helpers import assert_can_form_array, run_can_form_array
from solution import Solution

# %%
# Example test case
arr = [15, 88]
pieces = [[88], [15]]
expected = True

# %%
result = run_can_form_array(Solution, arr, pieces)
result

# %%
assert_can_form_array(result, expected)
