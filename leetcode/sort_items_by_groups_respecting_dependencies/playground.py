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
from helpers import assert_sort_items, run_sort_items
from solution import Solution

# %%
# Example test case
n = 8
m = 2
group = [-1, -1, 1, 0, 0, 1, 0, -1]
before_items: list[list[int]] = [[], [6], [5], [6], [3, 6], [], [], []]
expected = [6, 3, 4, 1, 5, 2, 0, 7]

# %%
result = run_sort_items(Solution, n, m, group, before_items)
result

# %%
assert_sort_items(result, expected, group, before_items)
