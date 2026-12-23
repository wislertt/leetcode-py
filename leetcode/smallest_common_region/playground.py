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
from helpers import assert_find_smallest_region, run_find_smallest_region
from solution import Solution

# %%
# Example test case
regions = [
    ["Earth", "North America", "South America"],
    ["North America", "United States", "Canada"],
    ["United States", "New York", "Boston"],
    ["Canada", "Ontario", "Quebec"],
    ["South America", "Brazil"],
]
region1 = "Quebec"
region2 = "New York"
expected = "North America"

# %%
result = run_find_smallest_region(Solution, regions, region1, region2)
result

# %%
assert_find_smallest_region(result, expected)
