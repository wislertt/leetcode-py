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
from helpers import assert_print_zero_even_odd, run_print_zero_even_odd
from solution import ZeroEvenOdd

# %%
# Example test case
n = 5
start_order = ["zero", "even", "odd"]
expected = "0102030405"

# %%
result = run_print_zero_even_odd(ZeroEvenOdd, n, start_order)
result

# %%
assert_print_zero_even_odd(result, expected)
