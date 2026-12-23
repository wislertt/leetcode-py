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
from helpers import assert_deepest_leaves_sum, run_deepest_leaves_sum
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8]
expected = 15

# %%
result = run_deepest_leaves_sum(Solution, root_list)
result

# %%
assert_deepest_leaves_sum(result, expected)
