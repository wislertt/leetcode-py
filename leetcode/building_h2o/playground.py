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
from helpers import assert_h2o, run_h2o
from solution import H2O

# %%
# Example test case
water = "OOHHHH"
expected = "HHOHHO"

# %%
result = run_h2o(H2O, water)
result

# %%
assert_h2o(result, expected)
