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
from helpers import assert_house_of_cards, run_house_of_cards
from solution import Solution

# %%
# Example test case
n = 16
expected = 2

# %%
result = run_house_of_cards(Solution, n)
result

# %%
assert_house_of_cards(result, expected)
