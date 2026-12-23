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
from helpers import assert_make_fancy_string, run_make_fancy_string
from solution import Solution

# %%
# Example test case
s = "leeetcode"
expected = "leetcode"

# %%
result = run_make_fancy_string(Solution, s)
result

# %%
assert_make_fancy_string(result, expected)
