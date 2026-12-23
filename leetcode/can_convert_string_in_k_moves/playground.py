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
from helpers import assert_can_convert_string, run_can_convert_string
from solution import Solution

# %%
# Example test case
s = "input"
t = "ouput"
k = 9
expected = True

# %%
result = run_can_convert_string(Solution, s, t, k)
result

# %%
assert_can_convert_string(result, expected)
