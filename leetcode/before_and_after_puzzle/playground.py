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
from helpers import assert_before_and_after_puzzles, run_before_and_after_puzzles
from solution import Solution

# %%
# Example test case
phrases = ["writing code", "code rocks"]
expected = ["writing code rocks"]

# %%
result = run_before_and_after_puzzles(Solution, phrases)
result

# %%
assert_before_and_after_puzzles(result, expected)
