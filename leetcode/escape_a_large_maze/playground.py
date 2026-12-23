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
from helpers import assert_is_escape_possible, run_is_escape_possible
from solution import Solution

# %%
# Example test case
blocked = [[0, 1], [1, 0]]
source = [0, 0]
target = [0, 2]
expected = False

# %%
result = run_is_escape_possible(Solution, blocked, source, target)
result

# %%
assert_is_escape_possible(result, expected)
