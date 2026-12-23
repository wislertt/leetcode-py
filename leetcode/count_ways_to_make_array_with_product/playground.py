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
from helpers import assert_ways_to_fill_array, run_ways_to_fill_array
from solution import Solution

# %%
# Example test case
queries = [[2, 6], [5, 1], [73, 660]]
expected = [4, 1, 50734910]

# %%
result = run_ways_to_fill_array(Solution, queries)
result

# %%
assert_ways_to_fill_array(result, expected)
