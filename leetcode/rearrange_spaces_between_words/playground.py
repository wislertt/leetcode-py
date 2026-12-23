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
from helpers import assert_reorder_spaces, run_reorder_spaces
from solution import Solution

# %%
# Example test case
text = "  this   is  a sentence "
expected = "this   is   a   sentence"

# %%
result = run_reorder_spaces(Solution, text)
result

# %%
assert_reorder_spaces(result, expected)
