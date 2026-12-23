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
from helpers import assert_bad_sensor, run_bad_sensor
from solution import Solution

# %%
# Example test case
sensor1 = [2, 3, 4, 5]
sensor2 = [2, 1, 3, 4]
expected = 1

# %%
result = run_bad_sensor(Solution, sensor1, sensor2)
result

# %%
assert_bad_sensor(result, expected)
