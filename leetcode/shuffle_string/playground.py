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
from helpers import assert_restore_string, run_restore_string
from solution import Solution

# %%
# Example test case
s = "codeleet"
indices = [4, 5, 6, 7, 0, 2, 1, 3]
expected = "leetcode"

# %%
result = run_restore_string(Solution, s, indices)
result

# %%
assert_restore_string(result, expected)
