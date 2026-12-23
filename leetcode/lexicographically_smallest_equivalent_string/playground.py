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
from helpers import assert_smallest_equivalent_string, run_smallest_equivalent_string
from solution import Solution

# %%
# Example test case
s1 = "parker"
s2 = "morris"
base_str = "parser"
expected = "makkek"

# %%
result = run_smallest_equivalent_string(Solution, s1, s2, base_str)
result

# %%
assert_smallest_equivalent_string(result, expected)
