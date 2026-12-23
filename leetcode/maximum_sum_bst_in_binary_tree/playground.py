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
from helpers import assert_max_sum_bst, run_max_sum_bst
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [4, 3, None, 1, 2]
expected = 2

# %%
result = run_max_sum_bst(Solution, root_list)
result

# %%
assert_max_sum_bst(result, expected)
