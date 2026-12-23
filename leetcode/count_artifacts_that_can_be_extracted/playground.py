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
from helpers import assert_dig_artifacts, run_dig_artifacts
from solution import Solution

# %%
# Example test case
n = 2
artifacts = [[0, 0, 0, 0], [0, 1, 1, 1]]
dig = [[0, 0], [0, 1]]
expected = 1

# %%
result = run_dig_artifacts(Solution, n, artifacts, dig)
result

# %%
assert_dig_artifacts(result, expected)
