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
from helpers import assert_final_value_after_operations, run_final_value_after_operations
from solution import Solution

# %%
# Example test case
operations = ["--X", "X++", "X++"]
expected = 1

# %%
result = run_final_value_after_operations(Solution, operations)
result

# %%
assert_final_value_after_operations(result, expected)
