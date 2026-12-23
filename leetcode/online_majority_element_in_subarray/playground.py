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
from helpers import assert_majority_checker, run_majority_checker
from solution import MajorityChecker

# %%
# Example test case
operations = ["MajorityChecker", "query", "query", "query"]
inputs: list[list[list[int]] | list[int]] = [
    [[1, 1, 2, 2, 1, 1]],
    [0, 5, 4],
    [0, 3, 3],
    [2, 3, 2],
]
expected = [None, 1, -1, 2]

# %%
result, checker = run_majority_checker(MajorityChecker, operations, inputs)
print(result)
checker

# %%
assert_majority_checker(result, expected)
