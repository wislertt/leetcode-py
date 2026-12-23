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
from helpers import assert_corp_flight_bookings, run_corp_flight_bookings
from solution import Solution

# %%
# Example test case
bookings = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]
n = 5
expected = [10, 55, 45, 25, 25]

# %%
result = run_corp_flight_bookings(Solution, bookings, n)
result

# %%
assert_corp_flight_bookings(result, expected)
