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
from helpers import assert_camel_match, run_camel_match
from solution import Solution

# %%
# Example test case
queries = ["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"]
pattern = "FB"
expected = [True, False, True, True, False]

# %%
result = run_camel_match(Solution, queries, pattern)
result

# %%
assert_camel_match(result, expected)
