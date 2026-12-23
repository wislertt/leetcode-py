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
from helpers import assert_print_in_order, run_print_in_order
from solution import Foo

# %%
# Example test case
nums = [1, 3, 2]
start_gap = 0.02
print_delay = 0.0
expected = "firstsecondthird"

# %%
result = run_print_in_order(Foo, nums, start_gap, print_delay)
result

# %%
assert_print_in_order(result, expected)
