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
from helpers import assert_smallest_sufficient_team, run_smallest_sufficient_team
from solution import Solution

# %%
# Example test case
req_skills = ["java", "nodejs", "reactjs"]
people = [["java"], ["nodejs"], ["nodejs", "reactjs"]]
expected = [0, 2]

# %%
result = run_smallest_sufficient_team(Solution, req_skills, people)
result

# %%
assert_smallest_sufficient_team(result, expected, req_skills, people)
