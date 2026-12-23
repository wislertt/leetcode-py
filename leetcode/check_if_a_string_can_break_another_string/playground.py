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
from helpers import assert_check_if_can_break, run_check_if_can_break
from solution import Solution

# %%
# Example test case
s1 = "abc"
s2 = "xya"
expected = True

# %%
result = run_check_if_can_break(Solution, s1, s2)
result

# %%
assert_check_if_can_break(result, expected)
