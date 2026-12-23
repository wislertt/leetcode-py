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
from helpers import assert_is_sum_equal, run_is_sum_equal
from solution import Solution

# %%
# Example test case
first_word = "acb"
second_word = "cba"
target_word = "cdb"
expected = True

# %%
result = run_is_sum_equal(Solution, first_word, second_word, target_word)
result

# %%
assert_is_sum_equal(result, expected)
