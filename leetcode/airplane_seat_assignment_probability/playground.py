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
from helpers import assert_nth_person_gets_nth_seat, run_nth_person_gets_nth_seat
from solution import Solution

# %%
# Example test case
n = 2
expected = 0.5

# %%
result = run_nth_person_gets_nth_seat(Solution, n)
result

# %%
assert_nth_person_gets_nth_seat(result, expected)
