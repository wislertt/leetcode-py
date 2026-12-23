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
from helpers import assert_max_power, run_max_power
from solution import Solution

# %%
# Example test case
s = "leetcode"
expected = 2

# %%
result = run_max_power(Solution, s)
result

# %%
assert_max_power(result, expected)
