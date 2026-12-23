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
from helpers import assert_stream_checker, run_stream_checker
from solution import StreamChecker

# %%
# Example test case
operations = ["StreamChecker", "query", "query", "query", "query"]
inputs: list[list[str] | list[list[str]]] = [[["abc", "xyz"]], ["a"], ["x"], ["y"], ["z"]]
expected: list[bool | None] = [None, False, False, False, True]

# %%
result, checker = run_stream_checker(StreamChecker, operations, inputs)
print(result)
checker

# %%
assert_stream_checker(result, expected)
