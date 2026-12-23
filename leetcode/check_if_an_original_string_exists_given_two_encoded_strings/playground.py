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
from helpers import assert_possibly_equals, run_possibly_equals
from solution import Solution

# %%
# Example test case
s1 = "internationalization"
s2 = "i18n"
expected = True

# %%
result = run_possibly_equals(Solution, s1, s2)
result

# %%
assert_possibly_equals(result, expected)
