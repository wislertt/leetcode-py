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
from helpers import assert_min_cost_set_time, run_min_cost_set_time
from solution import Solution

# %%
# Example test case
start_at = 1
move_cost = 2
push_cost = 1
target_seconds = 600
expected = 6

# %%
result = run_min_cost_set_time(Solution, start_at, move_cost, push_cost, target_seconds)
result

# %%
assert_min_cost_set_time(result, expected)
