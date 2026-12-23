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
from helpers import assert_print_vertically, run_print_vertically
from solution import Solution

# %%
# Example test case
s = "HOW ARE YOU"
expected = ["HAY", "ORO", "WEU"]

# %%
result = run_print_vertically(Solution, s)
result

# %%
assert_print_vertically(result, expected)
