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
from helpers import assert_mem_leak, run_mem_leak
from solution import Solution

# %%
# Example test case
memory1 = 8
memory2 = 11
expected = [6, 0, 4]

# %%
result = run_mem_leak(Solution, memory1, memory2)
result

# %%
assert_mem_leak(result, expected)
