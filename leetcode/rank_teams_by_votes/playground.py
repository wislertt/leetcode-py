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
from helpers import assert_rank_teams, run_rank_teams
from solution import Solution

# %%
# Example test case
votes = ["ABC", "ACB", "ABC", "ACB", "ACB"]
expected = "ACB"

# %%
result = run_rank_teams(Solution, votes)
result

# %%
assert_rank_teams(result, expected)
