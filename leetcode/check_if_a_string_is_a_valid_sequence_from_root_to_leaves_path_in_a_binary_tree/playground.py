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
from helpers import assert_is_valid_sequence, run_is_valid_sequence
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [0, 1, 0, 0, 1, 0, None, None, 1, 0, 0]
arr = [0, 1, 0, 1]
expected = True

# %%
result = run_is_valid_sequence(Solution, root_list, arr)
result

# %%
assert_is_valid_sequence(result, expected)
