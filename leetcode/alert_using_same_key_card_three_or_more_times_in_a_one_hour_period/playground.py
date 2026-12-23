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
from helpers import assert_alert_names, run_alert_names
from solution import Solution

# %%
# Example test case
key_name = ["daniel", "daniel", "daniel", "luis", "luis", "luis", "luis"]
key_time = ["10:00", "10:40", "11:00", "09:00", "11:00", "13:00", "15:00"]
expected = ["daniel"]

# %%
result = run_alert_names(Solution, key_name, key_time)
result

# %%
assert_alert_names(result, expected)
