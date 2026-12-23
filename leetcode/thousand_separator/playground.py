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
from helpers import assert_thousand_separator, run_thousand_separator
from solution import Solution

# %%
# Example test case
n = 1234
expected = "1.234"

# %%
result = run_thousand_separator(Solution, n)
result

# %%
assert_thousand_separator(result, expected)
