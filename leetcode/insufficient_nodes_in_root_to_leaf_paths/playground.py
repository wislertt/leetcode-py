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
from helpers import assert_sufficient_subset, run_sufficient_subset
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [5, 4, 8, 11, None, 17, 4, 7, 1, None, None, 5, 3]
limit = 22
expected_list: list[int | None] = [5, 4, 8, 11, None, 17, 4, 7, None, None, None, 5]

# %%
result = run_sufficient_subset(Solution, root_list, limit)
result

# %%
assert_sufficient_subset(result, expected_list)
