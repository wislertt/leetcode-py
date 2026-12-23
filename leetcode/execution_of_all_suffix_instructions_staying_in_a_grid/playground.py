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
from helpers import assert_execute_instructions, run_execute_instructions
from solution import Solution

# %%
# Example test case
n = 3
start_pos = [0, 1]
s = "RRDDLU"
expected = [1, 5, 4, 3, 1, 0]

# %%
result = run_execute_instructions(Solution, n, start_pos, s)
result

# %%
assert_execute_instructions(result, expected)
