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
from helpers import assert_sum_even_grandparent, run_sum_even_grandparent
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [6, 7, 8, 2, 7, 1, 3, 9, None, 1, 4, None, None, None, 5]
expected = 18

# %%
result = run_sum_even_grandparent(Solution, root_list)
result

# %%
assert_sum_even_grandparent(result, expected)
