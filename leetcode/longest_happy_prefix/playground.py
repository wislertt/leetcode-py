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
from helpers import assert_longest_prefix, run_longest_prefix
from solution import Solution

# %%
# Example test case
s = "level"
expected = "l"

# %%
result = run_longest_prefix(Solution, s)
result

# %%
assert_longest_prefix(result, expected)
