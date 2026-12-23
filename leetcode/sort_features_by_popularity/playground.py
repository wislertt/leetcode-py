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
from helpers import assert_sort_features, run_sort_features
from solution import Solution

# %%
# Example test case
features = ["cooler", "lock", "touch"]
responses = ["i like cooler cooler", "lock touch cool", "locker like touch"]
expected = ["touch", "cooler", "lock"]

# %%
result = run_sort_features(Solution, features, responses)
result

# %%
assert_sort_features(result, expected)
