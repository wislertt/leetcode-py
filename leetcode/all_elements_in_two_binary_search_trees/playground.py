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
from helpers import assert_get_all_elements, run_get_all_elements
from solution import Solution

# %%
# Example test case
root1_list: list[int | None] = [2, 1, 4]
root2_list: list[int | None] = [1, 0, 3]
expected = [0, 1, 1, 2, 3, 4]

# %%
result = run_get_all_elements(Solution, root1_list, root2_list)
result

# %%
assert_get_all_elements(result, expected)
