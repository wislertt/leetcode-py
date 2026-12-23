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
from helpers import assert_find_solution, run_find_solution
from solution import Solution

# %%
# Example test case
function_id = 1
z = 5
expected = [[1, 4], [2, 3], [3, 2], [4, 1]]

# %%
result = run_find_solution(Solution, function_id, z)
result

# %%
assert_find_solution(result, expected)
