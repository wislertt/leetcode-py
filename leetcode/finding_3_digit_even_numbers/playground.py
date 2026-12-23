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
from helpers import assert_find_even_numbers, run_find_even_numbers
from solution import Solution

# %%
# Example test case
digits = [2, 1, 3, 0]
expected = [102, 120, 130, 132, 210, 230, 302, 310, 312, 320]

# %%
result = run_find_even_numbers(Solution, digits)
result

# %%
assert_find_even_numbers(result, expected)
