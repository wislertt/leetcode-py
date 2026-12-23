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
from helpers import assert_min_number_of_frogs, run_min_number_of_frogs
from solution import Solution

# %%
# Example test case
croak_of_frogs = "croakcroak"
expected = 1

# %%
result = run_min_number_of_frogs(Solution, croak_of_frogs)
result

# %%
assert_min_number_of_frogs(result, expected)
