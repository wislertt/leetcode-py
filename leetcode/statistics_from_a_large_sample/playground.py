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
from helpers import assert_sample_stats, run_sample_stats
from solution import Solution

# %%
# Example test case
nonzero_counts = {1: 1, 2: 3, 3: 4}
expected = [1.0, 3.0, 2.375, 2.5, 3.0]

# %%
result = run_sample_stats(Solution, nonzero_counts)
result

# %%
assert_sample_stats(result, expected)
