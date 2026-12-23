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
from helpers import assert_get_folder_names, run_get_folder_names
from solution import Solution

# %%
# Example test case
names = ["gta", "gta(1)", "gta", "avalon"]
expected = ["gta", "gta(1)", "gta(2)", "avalon"]

# %%
result = run_get_folder_names(Solution, names)
result

# %%
assert_get_folder_names(result, expected)
