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
from helpers import assert_interpret, run_interpret
from solution import Solution

# %%
# Example test case
command = "G()(al)"
expected = "Goal"

# %%
result = run_interpret(Solution, command)
result

# %%
assert_interpret(result, expected)
