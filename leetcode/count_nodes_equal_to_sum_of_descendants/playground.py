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
from helpers import assert_equal_to_descendants, run_equal_to_descendants
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [10, 3, 4, 2, 1]
expected = 2

# %%
result = run_equal_to_descendants(Solution, root_list)
result

# %%
assert_equal_to_descendants(result, expected)
