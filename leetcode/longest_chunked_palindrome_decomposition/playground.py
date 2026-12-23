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
from helpers import assert_longest_decomposition, run_longest_decomposition
from solution import Solution

# %%
# Example test case
text = "ghiabcdefhelloadamhelloabcdefghi"
expected = 7

# %%
result = run_longest_decomposition(Solution, text)
result

# %%
assert_longest_decomposition(result, expected)
