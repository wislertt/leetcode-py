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
from helpers import assert_get_number_of_backlog_orders, run_get_number_of_backlog_orders
from solution import Solution

# %%
# Example test case
orders = [[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]
expected = 6

# %%
result = run_get_number_of_backlog_orders(Solution, orders)
result

# %%
assert_get_number_of_backlog_orders(result, expected)
