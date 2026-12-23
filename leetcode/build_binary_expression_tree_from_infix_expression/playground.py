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
from helpers import assert_exp_tree, run_exp_tree
from solution import Solution

# %%
# Example test case
s = "3*4-2*5"
expected_list: list[str | None] = ["-", "*", "*", "3", "4", "2", "5"]

# %%
result = run_exp_tree(Solution, s)
result

# %%
assert_exp_tree(result, expected_list)
