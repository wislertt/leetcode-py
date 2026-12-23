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
from helpers import assert_balance_bst, run_balance_bst
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, None, 2, None, 3, None, 4]
expected_list: list[int | None] = [2, 1, 3, None, None, None, 4]

# %%
result = run_balance_bst(Solution, root_list)
result

# %%
assert_balance_bst(result, expected_list)
