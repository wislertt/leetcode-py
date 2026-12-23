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
from helpers import assert_authentication_manager, run_authentication_manager
from solution import AuthenticationManager

# %%
# Example test case
operations = [
    "AuthenticationManager",
    "renew",
    "generate",
    "countUnexpiredTokens",
    "generate",
    "renew",
    "renew",
    "countUnexpiredTokens",
]
inputs = [[5], ["aaa", 1], ["aaa", 2], [6], ["bbb", 7], ["aaa", 8], ["bbb", 10], [15]]
expected = [None, None, None, 1, None, None, None, 0]

# %%
result, manager = run_authentication_manager(AuthenticationManager, operations, inputs)
print(result)
manager

# %%
assert_authentication_manager(result, expected)
