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
from helpers import assert_slowest_key, run_slowest_key
from solution import Solution

# %%
# Example test case
release_times = [9, 29, 49, 50]
keys_pressed = "cbcd"
expected = "c"

# %%
result = run_slowest_key(Solution, release_times, keys_pressed)
result

# %%
assert_slowest_key(result, expected)
