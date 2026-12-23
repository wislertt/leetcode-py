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
from helpers import assert_plates_between_candles, run_plates_between_candles
from solution import Solution

# %%
# Example test case
s = "**|**|***|"
queries = [[2, 5], [5, 9]]
expected = [2, 3]

# %%
result = run_plates_between_candles(Solution, s, queries)
result

# %%
assert_plates_between_candles(result, expected)
