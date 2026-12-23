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
from helpers import assert_generate_the_string, run_generate_the_string
from solution import Solution

# %%
# Example test case
n = 4
expected = "pppz"

# %%
result = run_generate_the_string(Solution, n)
result

# %%
assert_generate_the_string(result, expected)
