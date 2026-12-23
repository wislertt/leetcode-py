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
from helpers import assert_sub_str_hash, run_sub_str_hash
from solution import Solution

# %%
# Example test case
s = "leetcode"
power = 7
modulo = 20
k = 2
hash_value = 0
expected = "ee"

# %%
result = run_sub_str_hash(Solution, s, power, modulo, k, hash_value)
result

# %%
assert_sub_str_hash(result, expected)
