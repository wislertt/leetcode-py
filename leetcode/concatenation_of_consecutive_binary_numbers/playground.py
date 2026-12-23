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
from helpers import assert_concatenated_binary, run_concatenated_binary
from solution import Solution

# %%
# Example test case
n = 12
expected = 505379714

# %%
result = run_concatenated_binary(Solution, n)
result

# %%
assert_concatenated_binary(result, expected)
