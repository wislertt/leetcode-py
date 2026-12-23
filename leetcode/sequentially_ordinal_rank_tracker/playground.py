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
from helpers import assert_sor_tracker, run_sor_tracker
from solution import SORTracker

# %%
# Example test case
operations = [
    "SORTracker",
    "add",
    "add",
    "get",
    "add",
    "get",
    "add",
    "get",
    "add",
    "get",
    "add",
    "get",
    "get",
]
inputs: list[list[str | int]] = [
    [],
    ["bradford", 2],
    ["branford", 3],
    [],
    ["alps", 2],
    [],
    ["orland", 2],
    [],
    ["orlando", 3],
    [],
    ["alpine", 2],
    [],
    [],
]
expected = [
    None,
    None,
    None,
    "branford",
    None,
    "alps",
    None,
    "bradford",
    None,
    "bradford",
    None,
    "bradford",
    "orland",
]

# %%
result, tracker = run_sor_tracker(SORTracker, operations, inputs)
print(result)
tracker

# %%
assert_sor_tracker(result, expected)
