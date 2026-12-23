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
from helpers import assert_max_ancestor_diff, run_max_ancestor_diff
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]
expected = 7

# %%
result = run_max_ancestor_diff(Solution, root_list)
result

# %%
assert_max_ancestor_diff(result, expected)
