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
from helpers import assert_alphabet_board_path, run_alphabet_board_path
from solution import Solution

# %%
# Example test case
target = "leet"
expected = "DDR!UURRR!!DDD!"

# %%
result = run_alphabet_board_path(Solution, target)
result

# %%
assert_alphabet_board_path(result, target, expected)
