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
from helpers import assert_max_number_of_families, run_max_number_of_families
from solution import Solution

# %%
# Example test case
n = 3
reserved_seats = [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]
expected = 4

# %%
result = run_max_number_of_families(Solution, n, reserved_seats)
result

# %%
assert_max_number_of_families(result, expected)
