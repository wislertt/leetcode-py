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
from helpers import assert_paths_with_max_score, run_paths_with_max_score
from solution import Solution

# %%
# Example test case
board = ["E23", "2X2", "12S"]
expected = [7, 1]

# %%
result = run_paths_with_max_score(Solution, board)
result

# %%
assert_paths_with_max_score(result, expected)
