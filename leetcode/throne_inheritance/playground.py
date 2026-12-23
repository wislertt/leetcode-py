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
from helpers import assert_throne_inheritance, run_throne_inheritance
from solution import ThroneInheritance

# %%
# Example test case
operations = [
    "ThroneInheritance",
    "birth",
    "birth",
    "birth",
    "birth",
    "birth",
    "birth",
    "getInheritanceOrder",
    "death",
    "getInheritanceOrder",
]
inputs = [
    ["king"],
    ["king", "andy"],
    ["king", "bob"],
    ["king", "catherine"],
    ["andy", "matthew"],
    ["bob", "alex"],
    ["bob", "asha"],
    [None],
    ["bob"],
    [None],
]
expected = [
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    ["king", "andy", "matthew", "bob", "alex", "asha", "catherine"],
    None,
    ["king", "andy", "matthew", "alex", "asha", "catherine"],
]

# %%
result, throne = run_throne_inheritance(ThroneInheritance, operations, inputs)
print(result)
throne

# %%
assert_throne_inheritance(result, expected)
