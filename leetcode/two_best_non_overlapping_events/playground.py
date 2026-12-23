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
from helpers import assert_max_two_events, run_max_two_events
from solution import Solution

# %%
# Example test case
events = [[1, 3, 2], [4, 5, 2], [2, 4, 3]]
expected = 4

# %%
result = run_max_two_events(Solution, events)
result

# %%
assert_max_two_events(result, expected)
