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
from helpers import assert_min_cost_to_move_chips, run_min_cost_to_move_chips
from solution import Solution

# %%
# Example test case
position = [1, 2, 3]
expected = 1

# %%
result = run_min_cost_to_move_chips(Solution, position)
result

# %%
assert_min_cost_to_move_chips(result, expected)
