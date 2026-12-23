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
from helpers import assert_count_quadruples, run_count_quadruples
from solution import Solution

# %%
# Example test case
first_string = "abcd"
second_string = "bccda"
expected = 1

# %%
result = run_count_quadruples(Solution, first_string, second_string)
result

# %%
assert_count_quadruples(result, expected)
