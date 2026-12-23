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
from helpers import assert_to_hexspeak, run_to_hexspeak
from solution import Solution

# %%
# Example test case
num = "257"
expected = "IOI"

# %%
result = run_to_hexspeak(Solution, num)
result

# %%
assert_to_hexspeak(result, expected)
