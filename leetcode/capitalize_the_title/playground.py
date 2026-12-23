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
from helpers import assert_capitalize_title, run_capitalize_title
from solution import Solution

# %%
# Example test case
title = "capiTalIze tHe titLe"
expected = "Capitalize The Title"

# %%
result = run_capitalize_title(Solution, title)
result

# %%
assert_capitalize_title(result, expected)
