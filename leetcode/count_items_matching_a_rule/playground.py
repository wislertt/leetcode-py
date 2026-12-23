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
from helpers import assert_count_matches, run_count_matches
from solution import Solution

# %%
# Example test case
items = [["phone", "blue", "pixel"], ["computer", "silver", "lenovo"], ["phone", "gold", "iphone"]]
rule_key = "color"
rule_value = "silver"
expected = 1

# %%
result = run_count_matches(Solution, items, rule_key, rule_value)
result

# %%
assert_count_matches(result, expected)
