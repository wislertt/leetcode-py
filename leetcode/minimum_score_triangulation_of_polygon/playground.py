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
from helpers import assert_min_score_triangulation, run_min_score_triangulation
from solution import Solution

# %%
# Example test case
values = [1, 3, 1, 4, 1, 5]
expected = 13

# %%
result = run_min_score_triangulation(Solution, values)
result

# %%
assert_min_score_triangulation(result, expected)
