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
from helpers import assert_group_the_people, run_group_the_people
from solution import Solution

# %%
# Example test case
group_sizes = [2, 1, 3, 3, 3, 2]
expected = [[1], [0, 5], [2, 3, 4]]

# %%
result = run_group_the_people(Solution, group_sizes)
result

# %%
assert_group_the_people(result, group_sizes, expected)
