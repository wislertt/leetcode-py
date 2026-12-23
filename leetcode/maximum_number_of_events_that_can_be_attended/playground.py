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
from helpers import assert_max_events, run_max_events
from solution import Solution

# %%
# Example test case
events = [[1, 2], [2, 3], [3, 4]]
expected = 3

# %%
result = run_max_events(Solution, events)
result

# %%
assert_max_events(result, expected)
